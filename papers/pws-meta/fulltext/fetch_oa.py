"""Open-access full texts for the reports in ft_list.csv (protocol, section 11b: open access only, no author contact).

For every record, in this order, until a full text is found:
  1. Europe PMC full-text XML, then NCBI efetch (db=pmc) for author manuscripts;
  2. open-access locations in OpenAlex (by DOI or OpenAlex id; OpenAlex carries the Unpaywall locations), files in Zenodo,
     figshare and OSF, the record's own link and the DOI landing page: PDF, OJS galley, or the HTML text of an open article
     (at least 15,000 characters and a methods or results heading; tables are kept row by row);
  3. CORE full text (by CORE id, DOI or exact title).
Unpaywall itself requires an e-mail address: it is asked only if the address is set as
UNPAYWALL_EMAIL in .env (the author agreed to this on 2026-12-23). No other request carries personal data. A page that answers with a bot check is recorded as blocked and not worked around.

Every text is compared with the title of its record; "check" in title_match marks a possible wrong file.
Output (git-ignored): text/<rec_id>.txt, pdf/<rec_id>.pdf. Committed: retrieval_log.csv. Resumable.

Based on papers/kratom-use-disorder-prevalence/fulltext/fetch_oa.py, fetch_pmc.py and fetch_oa_html.py.
Run: .venv/Scripts/python.exe -I papers/pws-meta/fulltext/fetch_oa.py --run 2026-12-22 [--limit N] [--only R0001 ...]
     .venv/Scripts/python.exe -I papers/pws-meta/fulltext/fetch_oa.py --run 2026-12-22 --import-manual
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import sys
import threading
import time
from concurrent.futures import FIRST_COMPLETED, ThreadPoolExecutor, wait
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urljoin, urlsplit

import httpx
from lxml import etree
from lxml import html as lhtml

HERE = Path(__file__).resolve().parent
PAPER = HERE.parent
ROOT = PAPER.parents[1]
TEXT, PDF, MANUAL = HERE / "text", HERE / "pdf", HERE / "manual"
LOG = HERE / "retrieval_log.csv"
LOG_FIELDS = ["rec_id", "doi", "status", "source", "url", "chars", "pages", "title_match", "oa_links", "sha256", "tried", "at_utc"]
BOT = re.compile(r"just a moment|cf-chl|captcha|are you a robot|access denied|unusual traffic|making sure you", re.I)
SECTION = re.compile(r"\b(method|methods|methodology|results|findings|participants|measures|método|resultados|méthodes|résultats|methoden|ergebnisse)\b", re.I)
OJS_VIEW = re.compile(r"(/article/view/)(\d+)(?:/(\d+))?")
MAX_PDF = 60 * 1024 * 1024
MIN_HTML = 15_000


# Adobe private codes: old-style digits (U+F730-F739) and small capitals (U+F761-F77A), used by Blackwell journals of 2002-2007
OLDSTYLE = {0xF730 + k: str(k) for k in range(10)} | {0xF761 + k: chr(65 + k) for k in range(26)}


def env() -> dict[str, str]:
    out = {}
    for line in (ROOT / ".env").read_text(encoding="utf-8").splitlines():
        if "=" in line and not line.strip().startswith("#"):
            k, v = line.split("=", 1)
            out[k.strip()] = v.strip()
    return out


ENV = env()
client = httpx.Client(timeout=httpx.Timeout(25, connect=10), follow_redirects=True,
                      limits=httpx.Limits(max_connections=32, max_keepalive_connections=16),
                      headers={"User-Agent": "systematic-review-fulltext/1.0"})
HOSTS: dict[str, threading.Semaphore] = {}
HOSTS_LOCK = threading.Lock()


def utcnow() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def host_slot(url: str) -> threading.Semaphore:
    """At most three requests at a time to one host, one to CORE and NCBI (rate limits)."""
    h = urlsplit(url).netloc
    with HOSTS_LOCK:
        return HOSTS.setdefault(h, threading.Semaphore(1 if "core.ac.uk" in h or "ncbi.nlm" in h else 3))


def get(url: str, tries: int = 2, **kw) -> httpx.Response | None:
    for attempt in range(tries):
        try:
            with host_slot(url):
                r = client.get(url, **kw)
        except (httpx.HTTPError, httpx.InvalidURL, ValueError):
            time.sleep(2 * (attempt + 1))
            continue
        if r.status_code in (429, 500, 502, 503, 504) and attempt + 1 < tries:
            time.sleep(4 * (attempt + 1))
            continue
        return r
    return None


# ------------------------------------------------------------------ 1. PMC
def jats_to_text(xml: bytes) -> str:
    root = etree.fromstring(xml, parser=etree.XMLParser(recover=True, huge_tree=True))
    txt = lambda el: " ".join("".join(el.itertext()).split())  # noqa: E731
    out = []
    t = root.find(".//article-meta/title-group/article-title")
    if t is not None:
        out.append(f"TITLE: {txt(t)}")
    ab = root.find(".//article-meta/abstract")
    if ab is not None:
        out.append(f"=== Abstract ===\n{txt(ab)}")
    seen = set()

    def table(el) -> None:
        if el in seen:
            return
        seen.add(el)
        label, cap = el.find("label"), el.find("caption")
        out.append(f"=== {txt(label) if label is not None else 'Table'}: {txt(cap) if cap is not None else ''} ===")
        for tr in el.iter("tr"):
            out.append(" | ".join(txt(c) for c in tr if c.tag in ("td", "th")))
        for foot in el.findall("table-wrap-foot"):
            out.append(f"[table note] {txt(foot)}")
    body = root.find(".//body")
    if body is not None:
        for el in body.iter("sec", "p", "table-wrap"):
            if el.tag == "sec":
                title = el.find("title")
                if title is not None:
                    out.append(f"=== Section: {txt(title)} ===")
            elif el.tag == "p" and el.getparent() is not None and el.getparent().tag != "caption":
                if not any(a.tag == "table-wrap" for a in el.iterancestors()):
                    out.append(txt(el))
            elif el.tag == "table-wrap":
                table(el)
    # many PMC files keep tables and figures outside <body>, in <floats-group> or in appendices
    for el in root.iter("table-wrap"):
        table(el)
    for fig in root.iterfind(".//floats-group//fig"):
        out.append(f"=== {txt(fig.find('label')) if fig.find('label') is not None else 'Figure'}: "
                   f"{txt(fig.find('caption')) if fig.find('caption') is not None else ''} ===")
    return "\n".join(x for x in out if x)


def pmc(rec: dict) -> tuple[str | None, str, str, str]:
    q = f"EXT_ID:{rec['pmid']} AND SRC:MED" if rec.get("pmid") else (f'DOI:"{rec["doi"]}"' if rec.get("doi") else None)
    if not q:
        return None, "", "", "epmc:no id"
    r = get("https://www.ebi.ac.uk/europepmc/webservices/rest/search", params={"query": q, "format": "json", "resultType": "core"})
    hits = (r.json().get("resultList") or {}).get("result", []) if r is not None and r.status_code == 200 else []
    pmcid = next((h.get("pmcid") for h in hits if h.get("pmcid")), None)
    if not pmcid:
        return None, "", "", "epmc:no pmcid"
    rec["_pmcid"] = pmcid
    url = f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/fullTextXML"
    x = get(url)
    if x is not None and x.status_code == 200 and b"<body" in x.content:
        text = jats_to_text(x.content)
        if len(text) > 1500:
            return text, url, "europepmc_xml", f"epmc:{pmcid} ok"
    x = get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi",
            params={"db": "pmc", "id": pmcid.replace("PMC", ""), "retmode": "xml"})
    time.sleep(0.4)
    if x is not None and x.status_code == 200 and b"<body" in x.content:
        text = jats_to_text(x.content)
        if len(text) > 1500:
            return text, f"https://pmc.ncbi.nlm.nih.gov/articles/{pmcid}/", "pmc_efetch", f"pmc_efetch:{pmcid} ok"
    return None, "", "", f"pmc:{pmcid} no body"


# ------------------------------------------------------------------ 2. open-access locations
def compact(t: str | None) -> str:
    import unicodedata
    if len(re.findall(r"[a-z]", (t or "").lower())) < 15:   # titles in other scripts
        return re.sub(r"[\W_]+", "", unicodedata.normalize("NFKC", t or "").lower())
    t = unicodedata.normalize("NFKD", re.sub(r"<[^>]+>", " ", t or "")).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "", t)


def repository_pdfs(doi: str) -> list[tuple[str, str]]:
    """Direct file links from repository APIs: Zenodo, figshare (also institutional figshare), OSF preprints."""
    out = []
    d = re.sub(r"([./_])v\d+$", "", doi.lower())
    m = re.match(r"10\.5281/zenodo\.(\d+)$", d)
    if m:
        r = get(f"https://zenodo.org/api/records/{m.group(1)}")
        if r is None or r.status_code != 200:   # a concept DOI: take its latest version
            r = get(f"https://zenodo.org/api/records/{m.group(1)}/versions/latest")
        if r is not None and r.status_code == 200:
            for f in r.json().get("files") or []:
                link = (f.get("links") or {}).get("self") or ""
                if (f.get("key") or "").lower().endswith(".pdf") and link:
                    out.append(("zenodo", link))
    fig = r"10\.(?:6084/m9\.figshare\.|25959/|25949/|25405/ncl\.|1184/r1/|26180/|26188/|17608/k6\.auckland\.)"
    m = re.match(fig + r"(\d+)$", d)
    if m:
        out += figshare_article_pdfs(m.group(1))
    m = re.match(fig + r"c\.(\d+)$", d)   # a figshare collection: the PDFs of its articles
    if m:
        r = get(f"https://api.figshare.com/v2/collections/{m.group(1)}/articles", params={"page_size": 50})
        if r is not None and r.status_code == 200:
            for art in r.json()[:20]:
                out += figshare_article_pdfs(str(art.get("id")))
    m = re.match(r"10\.(?:31234|31219|17605|31235|31730)/osf\.io/([a-z0-9]+)", d)
    if m:
        out += osf_pdfs(m.group(1))
    return out


def figshare_article_pdfs(aid: str) -> list[tuple[str, str]]:
    r = get(f"https://api.figshare.com/v2/articles/{aid}")
    if r is None or r.status_code != 200:
        return []
    return [("figshare", f["download_url"]) for f in r.json().get("files") or []
            if (f.get("name") or "").lower().endswith(".pdf") and f.get("download_url")]


def osf_pdfs(guid: str) -> list[tuple[str, str]]:
    """OSF through its API: a preprint's primary file, or the PDFs stored in a project or registration."""
    out = []
    r = get(f"https://api.osf.io/v2/preprints/{guid}/")
    if r is not None and r.status_code == 200:
        rel = ((r.json().get("data") or {}).get("relationships") or {}).get("primary_file") or {}
        href = ((rel.get("links") or {}).get("related") or {}).get("href")
        f = get(href) if href else None
        if f is not None and f.status_code == 200:
            dl = (((f.json().get("data") or {}).get("links")) or {}).get("download")
            if dl:
                out.append(("osf_preprint", dl))
    for kind in ("nodes", "registrations"):
        r = get(f"https://api.osf.io/v2/{kind}/{guid}/files/osfstorage/")
        if r is not None and r.status_code == 200:
            items = list((r.json().get("data") or [])[:30])
            for item in [i for i in items if (i.get("attributes") or {}).get("kind") == "folder"][:5]:   # one level down
                sub = (((item.get("relationships") or {}).get("files") or {}).get("links") or {}).get("related", {}).get("href")
                s = get(sub) if sub else None
                if s is not None and s.status_code == 200:
                    items += (s.json().get("data") or [])[:30]
            for item in items:
                a = item.get("attributes") or {}
                if a.get("kind") == "file" and (a.get("name") or "").lower().endswith(".pdf"):
                    dl = (item.get("links") or {}).get("download")
                    if dl:
                        out.append(("osf_file", dl))
            break
    out.append(("osf", f"https://osf.io/{guid}/download"))
    return out


def unpaywall_links(doi: str) -> list[str]:
    r = get(f"https://api.unpaywall.org/v2/{doi}", params={"email": ENV["UNPAYWALL_EMAIL"]})
    locs = (r.json().get("oa_locations") or []) if r is not None and r.status_code == 200 else []
    return list(dict.fromkeys(loc[k] for loc in locs for k in ("url_for_pdf", "url", "url_for_landing_page") if loc.get(k)))


def candidates(rec: dict) -> tuple[list[tuple[str, str]], int]:
    """(source, url) pairs; the second value counts open-access links given by OpenAlex or Unpaywall."""
    cands, doi = [], rec.get("doi")
    ids = [f"doi:{doi}"] if doi else []
    ids += [s for s in rec["source_ids"].split(";") if re.fullmatch(r"W\d+", s)][:3]
    for i in ids[:3]:
        r = get(f"https://api.openalex.org/works/{i}",
                params={"select": "best_oa_location,locations", "api_key": ENV.get("OPENALEX_API_KEY", "")})
        if r is None or r.status_code != 200:
            continue
        w = r.json()
        for loc in [w.get("best_oa_location") or {}] + (w.get("locations") or []):
            if loc and loc.get("is_oa"):
                cands += [("openalex", loc[k]) for k in ("pdf_url", "landing_page_url") if loc.get(k)]
    if doi and ENV.get("UNPAYWALL_EMAIL"):
        cands += [("unpaywall", u) for u in unpaywall_links(doi)]
    n_oa = len({u for _, u in cands})
    if doi:
        cands += repository_pdfs(doi)
    if rec.get("_pmcid"):
        cands.append(("europepmc_render", f"https://europepmc.org/articles/{rec['_pmcid']}?pdf=render"))
    if rec.get("url"):
        cands.append(("record", rec["url"]))
    if doi:
        cands.append(("landing", f"https://doi.org/{doi}"))
    seen, out = set(), []
    for src, u in cands:
        if u and u.startswith("http") and u not in seen:
            seen.add(u)
            out.append((src, u))
    return out[:12], n_oa


def html_text(page: bytes) -> str:
    doc = lhtml.fromstring(page)
    for bad in doc.xpath("//script|//style|//nav|//header|//footer|//noscript|//aside|//form"):
        bad.drop_tree()
    root = (doc.xpath("//article") or doc.xpath("//main") or doc.xpath("//*[@id='content' or @class='content']") or [doc])[0]
    for tb in root.xpath(".//table"):
        rows = [" | ".join(" ".join(c.text_content().split()) for c in tr.xpath("./th|./td")) for tr in tb.xpath(".//tr")]
        tb.getparent().replace(tb, lhtml.fromstring(f"<pre>\n=== Table ===\n{chr(10).join(rows)}\n</pre>"))
    text = root.text_content()
    return re.sub(r"\n\s*\n+", "\n\n", re.sub(r"[ \t]+", " ", text)).strip()


def pdf_to_text(data: bytes) -> tuple[str, int]:
    import pymupdf
    doc = pymupdf.open(stream=data, filetype="pdf")
    parts = [f"=== Page {i + 1} ===\n{page.get_text().translate(OLDSTYLE)}" for i, page in enumerate(doc)]
    return "\n".join(parts), doc.page_count


def read_pdf(data: bytes) -> tuple[str | None, int]:
    try:
        text, pages = pdf_to_text(data[:MAX_PDF])
    except Exception:  # noqa: BLE001 - a broken PDF is just a failed candidate
        return None, 0
    return (text, pages) if len(text) > 1500 + 20 * pages else (None, pages)   # scans have page markers only


def open_link(src: str, url: str) -> tuple[dict | None, str]:
    r = get(url)
    if r is None:
        return None, "network"
    if r.content[:5] == b"%PDF-":
        text, pages = read_pdf(r.content)
        return ({"text": text, "source": "pdf", "url": url, "pages": pages, "data": r.content}, "pdf ok") if text else (None, "pdf without text")
    head = r.content[:400_000].decode("utf-8", "ignore")
    if BOT.search(head[:20_000]):
        return None, "blocked"
    if r.status_code != 200:
        return None, str(r.status_code)
    links = re.findall(r'<meta[^>]+name=["\']citation_pdf_url["\'][^>]+content=["\']([^"\']+)', head, re.I) \
        or re.findall(r'<meta[^>]+content=["\']([^"\']+)["\'][^>]+name=["\']citation_pdf_url', head, re.I)
    try:
        doc = lhtml.fromstring(r.content)
    except Exception:  # noqa: BLE001
        return None, "unparsable"
    links += [h for h in doc.xpath("//a[contains(@class,'pdf') or contains(@class,'galley')]/@href")
              if "/article/view/" in h or "/article/download/" in h][:2]
    links += [h for h in doc.xpath("//a/@href") if re.search(r"/bitstream/.+\.pdf|/bitstreams/[^/]+/download", h, re.I)][:2]   # DSpace
    note = "no pdf link"
    for link in dict.fromkeys(links):
        link = urljoin(str(r.url), link)
        m = OJS_VIEW.search(link)
        if m and m.group(3):
            link = link.replace(m.group(0), f"/article/download/{m.group(2)}/{m.group(3)}")
        p = get(link)
        if p is not None and p.content[:5] == b"%PDF-":
            text, pages = read_pdf(p.content)
            if text:
                return {"text": text, "source": "pdf", "url": link, "pages": pages, "data": p.content}, "pdf via page"
            note = "pdf without text"
        elif p is not None and BOT.search(p.content[:20_000].decode("utf-8", "ignore")):
            note = "pdf blocked"
    if src in ("openalex", "unpaywall"):   # the page itself is an open-access copy
        text = html_text(r.content)
        if len(text) >= MIN_HTML and SECTION.search(text):
            return {"text": text, "source": "oa_html", "url": str(r.url), "pages": "", "data": None}, "html ok"
    return None, note


# ------------------------------------------------------------------ 3. CORE
def core_wait(r: httpx.Response) -> float:
    """Seconds until CORE's limit resets (x-ratelimit-retry-after), at most 15 minutes; 10 s after a server error."""
    if r.status_code != 429:
        return 10
    try:
        t = datetime.strptime(r.headers["x-ratelimit-retry-after"], "%Y-%m-%dT%H:%M:%S%z")
        return min(900, max(2, (t - datetime.now(timezone.utc)).total_seconds() + 2))
    except (KeyError, ValueError):
        return 60


def core(rec: dict) -> tuple[str | None, str, str]:
    if not ENV.get("CORE_API_KEY"):
        return None, "", "core:no key"
    head = {"Authorization": f"Bearer {ENV['CORE_API_KEY']}"}
    words = re.findall(r"\w{4,}", rec.get("title") or "")[:8]   # CORE answers 500 to a title with ":" or "-" in the query
    jobs = [(f"https://api.core.ac.uk/v3/works/{s.split(':', 1)[1]}", None) for s in rec["source_ids"].split(";") if s.startswith("CORE:")][:2]
    if not jobs and rec.get("doi"):
        jobs = [("https://api.core.ac.uk/v3/search/works/", {"q": f'doi:"{rec["doi"]}"', "limit": 3})]
    elif not jobs and len(words) >= 3:
        jobs = [("https://api.core.ac.uk/v3/search/works/", {"q": f"title:({' AND '.join(words)})", "limit": 5})]
    tried = []
    for url, params in jobs:
        for k in range(6):
            r = get(url, params=params, headers=head, tries=1)
            if r is None or r.status_code not in (429, 500, 502, 503, 504) or (r.status_code != 429 and k):
                break
            time.sleep(core_wait(r))
        time.sleep(0.2)
        if r is None or r.status_code != 200:
            tried.append(f"core:{r.status_code if r is not None else 'network'}")
            continue
        for w in ([r.json()] if params is None else r.json().get("results") or []):
            ft = w.get("fullText") or ""
            if len(ft) > 1500 and (params is None or "doi:" in params["q"] or compact(w.get("title")) == compact(rec.get("title"))):
                return ft, f"https://core.ac.uk/works/{w.get('id')}", "; ".join(tried + ["core:ok"])
        tried.append("core:none")
    return None, "", "; ".join(tried) or "core:no id"


# ------------------------------------------------------------------ main
def title_match(title: str, text: str) -> str:
    t = compact(title)
    if len(t) >= 15 and t[:60] in compact(text):
        return "yes"
    words = {w for w in re.findall(r"\w{4,}", title.lower())}
    head = text[:8000].lower()
    return "yes" if words and sum(w in head for w in words) / len(words) >= 0.7 else "check"


def unpaywall_pass(rec: dict, prev: dict) -> dict:
    """For reports tried before Unpaywall was added: its open-access locations only."""
    row = {k: "" for k in LOG_FIELDS} | prev
    urls = unpaywall_links(rec["doi"])
    row["oa_links"] = max(int(row["oa_links"] or 0), len(urls))
    tried = [] if urls else ["unpaywall:no OA location"]
    for u in urls[:8]:
        found, note = open_link("unpaywall", u)
        tried.append(f"unpaywall:{note}")
        if found and title_match(rec["title"], found["text"]) == "yes":
            store(rec, row, found, utcnow())
            break
    row["tried"] = " | ".join(t for t in [row["tried"], *tried] if t)
    return row


def core_pass(rec: dict, prev: dict) -> dict:
    row = {k: "" for k in LOG_FIELDS} | prev
    text, url, note = core(rec)
    if text and (row["status"] != "retrieved" or title_match(rec["title"], text) == "yes"):   # else keep the file already there
        store(rec, row, {"text": text, "source": "core_fulltext", "url": url, "pages": "", "data": None}, utcnow())
    row["tried"] = " | ".join(t for t in (row["tried"], note) if t)
    return row


def store(rec: dict, row: dict, hit: dict, now: str) -> None:
    rid = rec["rec_id"]
    (TEXT / f"{rid}.txt").write_text(f"REC_ID: {rid}\nSOURCE: {hit['source']}\nURL: {hit['url']}\nRETRIEVED_UTC: {now}\n\n"
                                     + hit["text"], encoding="utf-8", errors="replace")
    if hit["data"]:
        (PDF / f"{rid}.pdf").write_bytes(hit["data"])
    row.update(status="retrieved", source=hit["source"], url=hit["url"], chars=len(hit["text"]), pages=hit["pages"],
               title_match=title_match(rec["title"], hit["text"]), at_utc=now,
               sha256=hashlib.sha256(hit["data"] or hit["text"].encode("utf-8", "replace")).hexdigest())


def process(rec: dict) -> dict:
    rid = rec["rec_id"]
    row = {k: "" for k in LOG_FIELDS} | {"rec_id": rid, "doi": rec.get("doi", ""), "status": "not retrieved", "chars": 0, "at_utc": utcnow()}
    text, url, source, note = pmc(rec)
    tried, hit = [note], None
    if text:
        hit = {"text": text, "source": source, "url": url, "pages": "", "data": None}
    second = None   # a file whose title does not match is kept only if nothing better is found
    if not hit:
        links, row["oa_links"] = candidates(rec)
        if rec.get("doi") and not any(src == "unpaywall" for src, _ in links):
            tried.append("unpaywall:nothing new")
        for src, u in links:
            found, note = open_link(src, u)
            tried.append(f"{src}:{note}")
            if found and title_match(rec["title"], found["text"]) == "yes":
                hit = found
                break
            second = second or found
    hit = hit or second
    if hit:
        store(rec, row, hit, row["at_utc"])
    row["tried"] = " | ".join(t for t in tried if t)
    return row


def save(done: dict) -> None:
    tmp = LOG.with_suffix(".tmp")
    with tmp.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=LOG_FIELDS, lineterminator="\n")
        w.writeheader()
        w.writerows(done[k] for k in sorted(done))
    for _ in range(20):   # Windows refuses the swap while another program reads the log; the next save writes every row again
        try:
            tmp.replace(LOG)
            return
        except PermissionError:
            time.sleep(0.25)


def recover(recs: dict, done: dict) -> int:
    """Log rows for texts that were saved by a run that stopped before it wrote its log."""
    n = 0
    for i in recs:
        f, pdf = TEXT / f"{i}.txt", PDF / f"{i}.pdf"
        if i in done or not f.exists():
            continue
        head, _, text = f.read_text(encoding="utf-8").partition("\n\n")
        h = dict(line.split(": ", 1) for line in head.splitlines() if ": " in line)
        if h.get("REC_ID") != i or len(text) < 1500:
            continue
        data = pdf.read_bytes() if pdf.exists() and h["SOURCE"] == "pdf" else None
        done[i] = {k: "" for k in LOG_FIELDS} | {
            "rec_id": i, "doi": recs[i].get("doi", ""), "status": "retrieved", "source": h["SOURCE"], "url": h.get("URL", ""), "chars": len(text),
            "pages": len(re.findall(r"^=== Page \d+ ===$", text, re.M)) if data else "", "title_match": title_match(recs[i]["title"], text),
            "sha256": hashlib.sha256(data or text.encode("utf-8")).hexdigest(), "tried": "row rebuilt from the saved text", "at_utc": h.get("RETRIEVED_UTC", "")}
        n += 1
    return n


def import_manual(recs: dict, done: dict) -> None:
    """PDFs R1 saved from a browser as manual/<rec_id>.pdf."""
    n = 0
    for p in sorted(MANUAL.glob("R*.pdf")):
        rid = p.stem
        if rid not in recs or done.get(rid, {}).get("source") == "manual_pdf":
            continue
        data = p.read_bytes()
        text, pages = read_pdf(data) if data[:5] == b"%PDF-" else (None, 0)
        if not text:
            print(f"{p.name}: no readable text")
            continue
        now = utcnow()
        (TEXT / f"{rid}.txt").write_text(f"REC_ID: {rid}\nSOURCE: manual_pdf\nURL: saved by R1 from a browser\nRETRIEVED_UTC: {now}\n\n{text}",
                                         encoding="utf-8", errors="replace")
        (PDF / f"{rid}.pdf").write_bytes(data)
        done[rid] = {k: "" for k in LOG_FIELDS} | done.get(rid, {}) | {
            "rec_id": rid, "doi": recs[rid].get("doi", ""), "status": "retrieved", "source": "manual_pdf", "url": "saved by R1 from a browser",
            "chars": len(text), "pages": pages, "title_match": title_match(recs[rid]["title"], text),
            "sha256": hashlib.sha256(data).hexdigest(), "at_utc": now}
        n += 1
    save(done)
    print(f"imported {n} PDFs saved by R1")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", required=True)
    ap.add_argument("--limit", type=int)
    ap.add_argument("--workers", type=int, default=12)
    ap.add_argument("--only", nargs="*", help="only these records")
    ap.add_argument("--import-manual", action="store_true")
    ap.add_argument("--refresh-xml", action="store_true", help="convert the PMC texts again (after a change of jats_to_text)")
    a = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    TEXT.mkdir(exist_ok=True)
    PDF.mkdir(exist_ok=True)
    want = [r["rec_id"] for r in csv.DictReader((HERE / "ft_list.csv").open(encoding="utf-8-sig"))]
    keep, recs = set(want), {}
    for line in (PAPER / "search" / "runs" / a.run / "records_unique.jsonl").open(encoding="utf-8"):
        u = json.loads(line)
        if u["rec_id"] in keep:
            recs[u["rec_id"]] = u
    done = {r["rec_id"]: r for r in csv.DictReader(LOG.open(encoding="utf-8-sig"))} if LOG.exists() else {}
    if a.import_manual:
        import_manual(recs, done)
        return
    if a.refresh_xml:
        ids = [i for i, r in done.items() if r["source"] in ("europepmc_xml", "pmc_efetch")]
        changed = []
        with ThreadPoolExecutor(max_workers=a.workers) as pool:
            for i, (text, url, source, _) in zip(ids, pool.map(lambda i: pmc(recs[i]), ids)):
                if text and hashlib.sha256(text.encode("utf-8")).hexdigest() != done[i]["sha256"]:
                    old = int(done[i]["chars"])
                    store(recs[i], done[i], {"text": text, "source": source, "url": url, "pages": "", "data": None}, utcnow())
                    changed.append((i, len(text) - old))
                elif not text:
                    print(f"{i}: not answered, old text kept", flush=True)
        save(done)
        print(f"{len(ids)} PMC texts, {len(changed)} changed; longer by a median of {sorted(c for _, c in changed)[len(changed) // 2] if changed else 0} characters")
        print("changed:", " ".join(i for i, _ in changed))
        return
    if n := recover(recs, done):
        save(done)
        print(f"{n} rows rebuilt from saved texts", flush=True)
    todo = [i for i in want if done.get(i, {}).get("status") != "retrieved" and (not a.only or i in a.only)][:a.limit]
    core_done = re.compile(r"core:(none|ok|no )")
    fresh = [i for i in todo if i not in done or a.only or done[i].get("tried", "").startswith("error")]
    later = [i for i in todo if i not in fresh and recs[i].get("doi") and "unpaywall:" not in done[i]["tried"] and ENV.get("UNPAYWALL_EMAIL")]
    print(f"{len(want)} reports: {len(fresh)} new, {len(later)} for Unpaywall only", flush=True)
    with ThreadPoolExecutor(max_workers=a.workers) as pool, ThreadPoolExecutor(max_workers=1) as slow:   # CORE: one queue of its own
        jobs = {pool.submit(process, recs[i]): (i, "main") for i in fresh}
        jobs |= {pool.submit(unpaywall_pass, recs[i], done[i]): (i, "unpaywall") for i in later}
        jobs |= {slow.submit(core_pass, recs[i], done[i]): (i, "core") for i in todo if i not in fresh and i not in later and not core_done.search(done[i]["tried"])}
        while jobs:
            ready, _ = wait(jobs, return_when=FIRST_COMPLETED)
            for fut in ready:
                i, kind = jobs.pop(fut)
                try:
                    row = fut.result()
                except Exception as e:  # noqa: BLE001 - one failed record must not stop the run
                    row = {k: "" for k in LOG_FIELDS} | done.get(i, {"rec_id": i, "doi": recs[i].get("doi", ""), "status": "not retrieved"})
                    row["tried"] = f"error: {e!r}"[:300] if kind == "main" else f"{row['tried']} | {kind} error: {e!r}"[:900]
                done[i] = row
                if kind != "core" and (row["status"] != "retrieved" or row["title_match"] == "check") and not core_done.search(row["tried"]):
                    jobs[slow.submit(core_pass, recs[i], row)] = (i, "core")
                print(f"[{len(jobs)} left] {i} {kind} {row['status']} {row['source']} {row['title_match']}", flush=True)
            save(done)
    print(f"retrieved {sum(r['status'] == 'retrieved' for r in done.values())} of {len(want)}", flush=True)


if __name__ == "__main__":
    main()
