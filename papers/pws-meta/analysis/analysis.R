# Planned analyses (protocol, sections 15 and 16; deviations.md). Input: analysis/data (build_data.py). Output: analysis/results, analysis/figures.
# Run: Rscript papers/pws-meta/analysis/analysis.R
suppressMessages({library(metafor); library(lme4)})
args <- commandArgs(FALSE); here <- dirname(sub("--file=", "", args[grep("--file=", args)]))
out <- file.path(here, "results"); fig <- file.path(here, "figures"); dir.create(out, FALSE); dir.create(fig, FALSE)
P <- read.csv(file.path(here, "data/prevalence.csv")); sec <- read.csv(file.path(here, "data/secondary.csv"))
warned <- character(); label <- ""
quiet <- function(e) withCallingHandlers(suppressMessages(e), warning = function(w) { warned <<- c(warned, paste0(label, ": ", conditionMessage(w))); invokeRestart("muffleWarning") })
save <- function(d, f) write.csv(d, file.path(out, f), row.names = FALSE, na = "")
pct <- function(x) round(100 * x, 1)
# C16: bobyqa in every mixed model; with the default optimiser of lme4 the standard errors of two secondary models failed (CI 3.63-3.69)
glmm <- function(...) { cl <- match.call(); cl[[1]] <- quote(metafor::rma.glmm); cl$control <- list(glmerCtrl = list(optimizer = "bobyqa")); eval(cl, parent.frame()) }
sane <- function(d) { r <- d$hi / d$lo; if (any(r[!is.na(r)] < 1.2)) stop("implausibly narrow interval: ", paste(d[which(r < 1.2), 1], collapse = "; ")); d }

## ---------- pooled prevalence (binomial-normal GLMM on the logit scale) ----------
prev <- function(d, name) {
  label <<- name; k <- nrow(d); x <- sum(d$cases); n <- sum(d$n)
  row <- data.frame(analysis = name, k = k, cases = x, n = n, est = NA, lo = NA, hi = NA, pi_lo = NA, pi_hi = NA, tau2 = NA, I2 = NA)
  if (k < 3) return(row)                                   # section 15b: at least three samples
  r <- tryCatch(quiet(glmm(measure = "PLO", xi = cases, ni = n, data = d, method = "ML")), error = function(e) { warned <<- c(warned, paste0(name, ": ", conditionMessage(e))); NULL })
  if (is.null(r)) return(row)
  p <- predict(r, transf = transf.ilogit)
  row[c("est", "lo", "hi", "pi_lo", "pi_hi")] <- pct(c(p$pred, p$ci.lb, p$ci.ub, p$pi.lb, p$pi.ub)); row$tau2 <- round(r$tau2, 3); row$I2 <- round(r$I2, 1); row
}
get <- function(o, g) { d <- P[P$outcome == o & P$group == g, ]; if (o == "L1") d <- d[d$same_registry == 0, ]; d }
pooled <- rbind(prev(get("L2", "del"), "L2 lifetime, deletion"), prev(get("L2", "mupd"), "L2 lifetime, mUPD"), prev(get("L2", "all"), "L2 lifetime, all people with PWS"),
                prev(get("L2", "adults"), "L2 lifetime, adults"), prev(get("L2", "icd"), "L2 lifetime, imprinting-centre defect"),
                prev(get("L1", "del"), "L1, deletion"), prev(get("L1", "mupd"), "L1, mUPD"), prev(get("L1", "all"), "L1, all people with PWS"))
save(pooled, "pooled.csv")

## ---------- odds ratio, mUPD versus deletion, within samples ----------
wide <- function(del, mup) { m <- merge(del, mup, by = "sample_id", suffixes = c(".d", ".u")); m$study <- m$study.d; m }
oddsr <- function(m, name, ...) {
  label <<- name; row <- data.frame(analysis = name, k = nrow(m), k_informative = sum(m$cases.d + m$cases.u > 0), OR = NA, lo = NA, hi = NA, pi_lo = NA, pi_hi = NA, tau2 = NA, p = NA)
  if (row$k_informative < 3) return(row)
  a <- list(...); r <- tryCatch(quiet(if (identical(a$iv, TRUE)) rma(measure = "OR", ai = cases.u, n1i = n.u, ci = cases.d, n2i = n.d, data = m, method = "REML", test = "knha", add = 0.5, to = "only0")
    else glmm(measure = "OR", ai = cases.u, n1i = n.u, ci = cases.d, n2i = n.d, data = m, method = "ML", model = if (is.null(a$model)) "UM.FS" else a$model, drop00 = is.null(a$keep00))),
    error = function(e) { warned <<- c(warned, paste0(name, ": ", conditionMessage(e))); NULL })
  if (is.null(r)) return(row)
  p <- predict(r, transf = exp); row[c("OR", "lo", "hi", "pi_lo", "pi_hi")] <- round(c(p$pred, p$ci.lb, p$ci.ub, p$pi.lb, p$pi.ub), 2)
  row$tau2 <- round(r$tau2, 3); row$p <- signif(r$pval, 3); row
}
D <- get("L2", "del"); U <- get("L2", "mupd"); M <- wide(D, U)
ors <- rbind(oddsr(M, "L2 lifetime, mUPD vs deletion"), oddsr(wide(get("L1", "del"), get("L1", "mupd")), "L1, mUPD vs deletion"))
save(sane(ors), "odds_ratio.csv")
e <- escalc(measure = "OR", ai = cases.u, n1i = n.u, ci = cases.d, n2i = n.d, data = M, add = 0.5, to = "only0")
save(data.frame(sample = M$sample_id, study = M$study, del = paste0(M$cases.d, "/", M$n.d), mupd = paste0(M$cases.u, "/", M$n.u), OR = round(exp(e$yi), 2),
                lo = round(exp(e$yi - 1.96 * sqrt(e$vi)), 2), hi = round(exp(e$yi + 1.96 * sqrt(e$vi)), 2)), "or_by_study.csv")

## ---------- sensitivity analyses S1-S18 ----------
swap <- function(d, o, g) { x <- get(o, g); rbind(d[!d$sample_id %in% x$sample_id, ], x) }
A <- get("L2", "all"); sens <- NULL; sor <- NULL
add <- function(name, d, u, a, or = TRUE) {
  sens <<- rbind(sens, cbind(group = "deletion", prev(d, name)), cbind(group = "mUPD", prev(u, name)), cbind(group = "all", prev(a, name)))
  if (or) sor <<- rbind(sor, oddsr(wide(d, u), name))
}
keep <- function(f) list(D[f(D), ], U[f(U), ], A[f(A), ])
run <- function(name, f) { x <- keep(f); add(name, x[[1]], x[[2]], x[[3]]) }
add("Main analysis", D, U, A)
add("S1 categories that include affective disorder without mention of psychosis added", D, U, swap(A, "S1_broad", "all"), or = FALSE)
run("S2 interview or clinical diagnosis only", function(d) d$clinical == 1)
run("S2b caregivers' reports of a diagnosis only", function(d) d$method == "informant")
run("S3 genetically confirmed samples only", function(d) d$genetic == 1)
add("S4 mUPD only, no mixed non-deletion groups", D[!D$sample_id %in% U$sample_id[U$nondel == 1], ], U[U$nondel == 0, ], A)
{ a <- D$adult == 1; add("S5 adult samples only", D[a, ], U[U$adult == 1, ], get("L2", "adults"))
  b <- function(d) d[d$adult_strict == 1, ]; add("S5b samples with all participants aged 18 or older", b(D), b(U), b(get("L2", "adults"))) }
run("S6 census, consecutive or population sampling (JBI 2 = yes)", function(d) d$jbi_2 == "yes")
run("S7 smaller sample of possibly overlapping pairs left out", function(d) !d$sample_id %in% c("S09", "S12", "S35", if (any(d$group == "all")) "S17"))
alt <- function(d, g) { x <- get("S7_alt", g); rbind(d[!d$sample_id %in% x$replaces, ], x) }
add("S7 other report of the same study (4 pairs)", alt(D, "del"), alt(U, "mupd"), alt(A, "all"))
add("S8 current-only estimates added", rbind(D, get("S8_current", "del")), rbind(U, get("S8_current", "mupd")), rbind(A, get("S8_current", "all")))
run("S9 published in journals only", function(d) d$published == 1)
add("S12 'history of psychosis' without criteria counted as L2", swap(D, "S12_records", "del"), swap(U, "S12_records", "mupd"), swap(A, "S12_records", "all"))
{ d <- D; u <- U; i <- d$sample_id == "S09"; d$n[i] <- 15; u$n[u$sample_id == "S09"] <- 11; add("S13 S09 with subtypes as in its text", d, u, A) }
add("S14 S21 with five people not examined", swap(D, "S14_unseen", "del"), swap(U, "S14_unseen", "mupd"), swap(A, "S14_unseen", "all"))
add("S15 S25 restricted to people older than 13", swap(D, "S15_over13", "del"), swap(U, "S15_over13", "mupd"), swap(A, "S15_over13", "all"))
{ s <- sec; s$sample_id <- paste0("Q", seq_len(nrow(s))); f <- function(d, x, n) { q <- d[rep(1, nrow(s)), ]; q$sample_id <- s$sample_id; q$study <- s$study; q$cases <- s[[x]]; q$n <- s[[n]]; rbind(d, q) }
  add("S16 with counts quoted in a systematic review (1 cohort)", f(D, "x_del", "n_del"), f(U, "x_mupd", "n_mupd"), A) }
run("S17 registry with unverified diagnoses left out", function(d) d$sample_id != "S26")
add("S18 S32 with cases that appeared during follow-up", swap(D, "S18_followup", "del"), swap(U, "S18_followup", "mupd"), swap(A, "S18_followup", "all"))
iv <- function(d, name) { label <<- name; r <- quiet(rma(measure = "PLO", xi = cases, ni = n, data = d, method = "REML", test = "knha", add = 0.5, to = "only0")); p <- predict(r, transf = transf.ilogit)
  data.frame(analysis = name, k = nrow(d), cases = sum(d$cases), n = sum(d$n), est = pct(p$pred), lo = pct(p$ci.lb), hi = pct(p$ci.ub), pi_lo = pct(p$pi.lb), pi_hi = pct(p$pi.ub), tau2 = round(r$tau2, 3), I2 = round(r$I2, 1)) }
n10 <- "S10 inverse variance, REML, Hartung-Knapp"
sens <- rbind(sens, cbind(group = "deletion", iv(D, n10)), cbind(group = "mUPD", iv(U, n10)), cbind(group = "all", iv(A, n10)))
sor <- rbind(sor, oddsr(M, n10, iv = TRUE), oddsr(M, "S10 random study effects, all studies (UM.RS)", model = "UM.RS", keep00 = TRUE))
save(sens, "sensitivity_prevalence.csv"); save(sane(sor), "sensitivity_or.csv")

## ---------- S11 leave-one-out ----------
loo <- do.call(rbind, lapply(sort(unique(c(A$sample_id, D$sample_id))), function(s) {
  st <- (rbind(A, D))$study[match(s, rbind(A, D)$sample_id)]; g <- function(d) if (s %in% d$sample_id) prev(d[d$sample_id != s, ], paste("LOO", s))$est else NA
  o <- if (s %in% M$sample_id) oddsr(M[M$sample_id != s, ], paste("LOO", s)) else data.frame(OR = NA, lo = NA, hi = NA)
  data.frame(left_out = s, study = st, deletion = g(D), mUPD = g(U), all = g(A), OR = o$OR, lo = o$lo, hi = o$hi) }))
save(loo, "leave_one_out.csv")

## ---------- moderators: three-level model on the subtype estimates; age ----------
L <- rbind(transform(D, sub = "deletion"), transform(U, sub = "mUPD")); L15 <- rbind(transform(get("S15_over13", "del"), sub = "deletion"), transform(get("S15_over13", "mupd"), sub = "mUPD"))
LA <- rbind(L[L$sample_id != "S25", ], L15)                # C6: only the age of those older than 13 is known in S25
LA$age10 <- (LA$age - 25) / 10; LA$id <- seq_len(nrow(LA)); L$id <- seq_len(nrow(L))
fit3 <- function(f, d, name) { label <<- name; m <- quiet(glmer(update(f, . ~ . + (1 | sample_id/id)), data = d, family = binomial, control = glmerControl(optimizer = "bobyqa", optCtrl = list(maxfun = 2e5))))
  v <- as.data.frame(VarCorr(m)); if (any(v$vcov < 1e-6)) m <- quiet(glmer(update(f, if (v$vcov[1] < 1e-6) . ~ . + (1 | sample_id) else . ~ . + (1 | id)), data = d, family = binomial, control = glmerControl(optimizer = "bobyqa", optCtrl = list(maxfun = 2e5)))); m }
tab <- function(m, name) { s <- coef(summary(m)); data.frame(model = name, term = rownames(s), OR = round(exp(s[, 1]), 2), lo = round(exp(s[, 1] - 1.96 * s[, 2]), 2), hi = round(exp(s[, 1] + 1.96 * s[, 2]), 2),
  p = signif(s[, 4], 3), estimates = nobs(m), samples = length(unique(L$sample_id)), variance = paste(sprintf("%s %.3f", as.data.frame(VarCorr(m))$grp, as.data.frame(VarCorr(m))$vcov), collapse = "; ")) }
m0 <- fit3(cbind(cases, n - cases) ~ sub, L, "subtype"); m1 <- fit3(cbind(cases, n - cases) ~ sub + age10 + clinical, LA, "subtype + age + method"); m2 <- fit3(cbind(cases, n - cases) ~ sub + age10, LA, "subtype + age")
mods <- rbind(tab(m0, "subtype"), tab(m1, "pre-specified: subtype, age per 10 years, interview or clinical diagnosis"), tab(m2, "subtype, age per 10 years"))
save(sane(mods[mods$term != "(Intercept)", ]), "moderators_main.csv")
pred <- function(m, name) { g <- expand.grid(sub = c("deletion", "mUPD"), age = c(15, 25, 35)); g$age10 <- (g$age - 25) / 10; g$clinical <- 1; X <- model.matrix(delete.response(terms(m)), g)
  l <- drop(X %*% fixef(m)); se <- sqrt(diag(X %*% as.matrix(vcov(m)) %*% t(X))); data.frame(model = name, subtype = g$sub, age = g$age, est = pct(plogis(l)), lo = pct(plogis(l - 1.96 * se)), hi = pct(plogis(l + 1.96 * se))) }
# post hoc (rule 19): does the subtype contrast depend on the method of diagnosis?
m3 <- fit3(cbind(cases, n - cases) ~ sub * clinical + age10, LA, "subtype x method + age"); full <- function(f) quiet(glmer(update(f, . ~ . + (1 | sample_id/id)), data = LA, family = binomial, control = glmerControl(optimizer = "bobyqa", optCtrl = list(maxfun = 2e5))))
lr <- anova(full(cbind(cases, n - cases) ~ sub + age10 + clinical), full(cbind(cases, n - cases) ~ sub * clinical + age10))   # both with the full random part, so that the models are nested
lin <- function(w, name) { b <- sum(w * fixef(m3)); s <- sqrt(drop(t(w) %*% as.matrix(vcov(m3)) %*% w)); data.frame(term = name, OR = round(exp(b), 2), lo = round(exp(b - 1.96 * s), 2), hi = round(exp(b + 1.96 * s), 2)) }
cf <- names(fixef(m3)); w <- function(...) as.numeric(cf %in% c(...))
save(sane(cbind(rbind(lin(w("submUPD", "submUPD:clinical"), "mUPD versus deletion, interview or clinical diagnosis"), lin(w("submUPD"), "mUPD versus deletion, case records or caregivers' reports"), lin(w("submUPD:clinical"), "ratio of the two odds ratios"), lin(w("age10"), "age, per 10 years")),
  p_interaction = signif(lr[["Pr(>Chisq)"]][2], 3), variance = paste(sprintf("%s %.3f", as.data.frame(VarCorr(m3))$grp, as.data.frame(VarCorr(m3))$vcov), collapse = "; "))), "moderators_interaction.csv")
save(rbind(pred(m3, "post hoc, with interaction of subtype and method (interview or clinical diagnosis)"), pred(m1, "pre-specified (interview or clinical diagnosis)"), pred(m2, "without method")), "predicted_by_age.csv")
Y <- escalc(measure = "PLO", xi = cases, ni = n, data = LA, add = 0.5, to = "only0"); rv <- quiet(rma.mv(yi, vi, mods = ~ sub + age10 + clinical, random = ~ 1 | sample_id/id, data = Y)); rr <- robust(rv, cluster = sample_id, clubSandwich = TRUE)
save(data.frame(term = rownames(rr$beta), OR = round(exp(rr$beta[, 1]), 2), lo = round(exp(rr$ci.lb), 2), hi = round(exp(rr$ci.ub), 2), df = round(rr$dfs, 1), p = signif(rr$pval, 3)), "moderators_check_robust.csv")
# exploratory, one at a time (k >= 10)
one <- function(d, v, name, ref = NULL) { x <- d[!is.na(d[[v]]) & d[[v]] != "", ]; if (nrow(x) < 10 || length(unique(x[[v]])) < 2) return(data.frame(set = name, moderator = v, k = nrow(x), term = "fewer than 10 samples or no contrast", OR = NA, lo = NA, hi = NA, p = NA))
  if (is.character(x[[v]])) x[[v]] <- factor(x[[v]]); label <<- paste(name, v); r <- tryCatch(quiet(glmm(measure = "PLO", xi = cases, ni = n, mods = as.formula(paste("~", v)), data = x, method = "ML")), error = function(e) NULL)
  if (is.null(r)) return(data.frame(set = name, moderator = v, k = nrow(x), term = "model did not converge", OR = NA, lo = NA, hi = NA, p = NA))
  data.frame(set = name, moderator = v, k = r$k, term = rownames(r$beta)[-1], OR = round(exp(r$beta[-1]), 2), lo = round(exp(r$ci.lb[-1]), 2), hi = round(exp(r$ci.ub[-1]), 2), p = signif(r$pval[-1], 3)) }
A$europe <- as.integer(A$region == "Europe"); A$registry <- as.integer(A$frame == "registry_survey"); A$jbi2 <- as.integer(A$jbi_2 == "yes"); A$jbi6 <- as.integer(A$jbi_6 == "yes"); A$jbi9 <- as.integer(A$jbi_9 == "yes"); A$year10 <- (A$pub_year - 2015) / 10; A$male10 <- A$pct_male / 10; A$gh10 <- A$gh / 10
save(do.call(rbind, lapply(c("clinical", "registry", "genetic", "europe", "year10", "male10", "gh10", "jbi2", "jbi6", "jbi9", "published", "adult"), function(v) one(A, v, "L2, all people with PWS"))), "moderators_exploratory.csv")

## ---------- small-study checks (section 16) ----------
bias <- do.call(rbind, lapply(list(list(A, "all people with PWS"), list(D, "deletion"), list(U, "mUPD")), function(z) { d <- z[[1]]; d$inv <- 1 / sqrt(d$n); label <<- paste("small-study", z[[2]])
  r <- quiet(glmm(measure = "PLO", xi = cases, ni = n, mods = ~ inv, data = d, method = "ML")); data.frame(set = z[[2]], k = r$k, slope_logit_per_unit = round(r$beta[2], 2), lo = round(r$ci.lb[2], 2), hi = round(r$ci.ub[2], 2), p = signif(r$pval[2], 3)) }))
# odds ratio: regression test and influence on the inverse-variance model (sections 15c and 16)
fo <- rma(measure = "OR", ai = cases.u, n1i = n.u, ci = cases.d, n2i = n.d, data = M, method = "REML", add = 0.5, to = "only0"); rt <- regtest(fo); inf <- influence(fo)
fs <- rma(yi, vi, mods = ~ sqrt(vi), data = data.frame(yi = as.numeric(fo$yi), vi = fo$vi))   # the same regression, for the slope
bias <- rbind(bias, data.frame(set = "odds ratio, mUPD versus deletion (standard error)", k = fo$k, slope_logit_per_unit = round(fs$beta[2], 2), lo = round(fs$ci.lb[2], 2), hi = round(fs$ci.ub[2], 2), p = signif(rt$pval, 3)))
save(data.frame(study = M$study, rstudent = round(inf$inf$rstudent, 2), cooks_distance = round(inf$inf$cook.d, 2), influential = inf$is.infl), "influence_or.csv")
save(bias, "small_study.csv")

## ---------- figures ----------
inkpdf <- function(f, w, h) { pdf(file.path(fig, paste0(f, ".pdf")), w, h, useDingbats = FALSE); par(mar = c(4, 0.5, 1.5, 0.5), family = "sans", cex = 0.85) }
fprev <- function(d, title) { d <- d[order(d$cases / d$n), ]; e <- escalc(measure = "PLO", xi = cases, ni = n, data = d, add = 0.5, to = "only0"); ci <- t(sapply(seq_len(nrow(d)), function(i) binom.test(d$cases[i], d$n[i])$conf.int))
  r <- quiet(glmm(measure = "PLO", xi = cases, ni = n, data = d, method = "ML")); p <- predict(r, transf = transf.ilogit)
  forest(d$cases / d$n, ci.lb = ci[, 1], ci.ub = ci[, 2], slab = d$study, ilab = paste0(d$cases, "/", d$n), ilab.xpos = -0.1, xlim = c(-0.75, 1.4), alim = c(0, 1), at = seq(0, 1, 0.2), refline = NA, ylim = c(-2, nrow(d) + 3), psize = 1, efac = 0.6,
         xlab = "Lifetime prevalence of psychotic illness", header = c(title, "Prevalence [95% CI]"), digits = 2)
  addpoly(p$pred, ci.lb = p$ci.lb, ci.ub = p$ci.ub, pi.lb = p$pi.lb, pi.ub = p$pi.ub, row = -1, mlab = sprintf("Pooled (k = %d)", r$k), efac = 0.8); abline(h = 0) }
inkpdf("forest_deletion", 7, 4.6); fprev(D, "Deletion"); dev.off(); inkpdf("forest_mupd", 7, 4.6); fprev(U, "mUPD"); dev.off(); inkpdf("forest_all", 7, 5.6); fprev(A, "All people with PWS"); dev.off()
inkpdf("funnel_or", 5, 4.2); par(mar = c(4, 4, 1, 1)); funnel(fo, atransf = exp, at = log(c(0.05, 0.25, 1, 4, 16, 64, 256)), xlab = "Odds ratio, mUPD versus deletion", ylab = "Standard error"); dev.off()
inkpdf("forest_or", 7.5, 4.6); o <- order(e$yi); r <- quiet(glmm(measure = "OR", ai = cases.u, n1i = n.u, ci = cases.d, n2i = n.d, data = M, method = "ML", model = "UM.FS"))
forest(e$yi[o], e$vi[o], slab = M$study[o], ilab = cbind(paste0(M$cases.u, "/", M$n.u), paste0(M$cases.d, "/", M$n.d))[o, ], ilab.xpos = c(-5.2, -3.8), xlim = c(-10, 9.5), at = log(c(0.05, 0.25, 1, 4, 16, 64, 256)), atransf = exp, ylim = c(-2, nrow(M) + 3), psize = 1, efac = 0.6,
       xlab = "Odds ratio, mUPD versus deletion", header = c("Study", "OR [95% CI]")); text(c(-5.2, -3.8), nrow(M) + 2, c("mUPD", "Deletion"), font = 2); addpoly(r, row = -1, mlab = "Pooled", addpred = TRUE, efac = 0.8); dev.off()

writeLines(unique(warned), file.path(out, "warnings.txt")); writeLines(capture.output(sessionInfo()), file.path(here, "sessionInfo.txt"))
print(pooled, row.names = FALSE); print(ors, row.names = FALSE); cat(length(unique(warned)), "warnings or errors, see results/warnings.txt\n")
