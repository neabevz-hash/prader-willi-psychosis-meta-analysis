# Independent check of the main results: the same models written directly in lme4, several optimisers and integration settings,
# and metafor's approximate conditional model (CM.AL; meant for rare outcomes, so it is shown for comparison only). Run: Rscript papers/pws-meta/analysis/check_main.R
suppressMessages({library(metafor); library(lme4)})
P <- read.csv("papers/pws-meta/analysis/data/prevalence.csv"); L <- P[P$outcome == "L2" & P$group %in% c("del", "mupd"), ]; L$u <- as.integer(L$group == "mupd")
show <- function(n, b, se, tau2) cat(sprintf("%-46s OR %.2f [%.2f; %.2f]  tau2 %.3f\n", n, exp(b), exp(b - 1.96 * se), exp(b + 1.96 * se), tau2))
for (op in c("bobyqa", "Nelder_Mead", "nloptwrap")) for (q in c(1, 7)) {
  m <- suppressWarnings(glmer(cbind(cases, n - cases) ~ factor(sample_id) + u + (0 + u | sample_id), data = L, family = binomial, nAGQ = q, control = glmerControl(optimizer = op, optCtrl = if (op == "nloptwrap") list() else list(maxfun = 2e5))))
  show(paste("UM.FS, u = 0/1,", op, "nAGQ", q), fixef(m)["u"], sqrt(vcov(m)["u", "u"]), VarCorr(m)[[1]][1]) }
L$c <- L$u - 0.5
for (op in c("bobyqa", "nloptwrap")) { m <- suppressWarnings(glmer(cbind(cases, n - cases) ~ factor(sample_id) + c + (0 + c | sample_id), data = L, family = binomial, nAGQ = 7, control = glmerControl(optimizer = op)))
  show(paste("UM.FS, u = -1/2, +1/2,", op, "nAGQ 7"), fixef(m)["c"], sqrt(vcov(m)["c", "c"]), VarCorr(m)[[1]][1]) }
W <- merge(L[L$u == 0, ], L[L$u == 1, ], by = "sample_id")
for (mod in c("CM.AL", "UM.FS")) { r <- suppressWarnings(rma.glmm(measure = "OR", ai = cases.y, n1i = n.y, ci = cases.x, n2i = n.x, data = W, model = mod)); show(paste("metafor", mod), r$beta[1], r$se, r$tau2) }
for (g in c("del", "mupd")) { d <- L[L$group == g, ]; for (op in c("bobyqa", "nloptwrap")) { m <- suppressWarnings(glmer(cbind(cases, n - cases) ~ 1 + (1 | sample_id), data = d, family = binomial, nAGQ = 7, control = glmerControl(optimizer = op))); s <- sqrt(vcov(m)[1])
  cat(sprintf("%-46s %.1f%% [%.1f; %.1f]  tau2 %.3f\n", paste("prevalence", g, op), 100 * plogis(fixef(m)), 100 * plogis(fixef(m) - 1.96 * s), 100 * plogis(fixef(m) + 1.96 * s), VarCorr(m)[[1]][1])) } }
h <- mantelhaen.test(xtabs(cbind(cases, n - cases) ~ u + sample_id, L) |> aperm(c(1, 3, 2))); cat("Mantel-Haenszel common OR (mUPD vs deletion):", round(1 / h$estimate, 2), "or", round(h$estimate, 2), "\n")
