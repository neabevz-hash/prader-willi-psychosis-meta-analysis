# Check that the planned models run on data of the expected shape (protocol, section 15b-c). INVENTED numbers, written
# before the search: small samples, zero cells, two studies without cases in either group. Not results.
# Run: Rscript papers/pws-meta/analysis/model_check.R
suppressMessages(library(metafor))
d <- data.frame(st = 1:9, age = c(38, 31, 36, 27, 30, 17, 9, 22, 8),
                xu = c(5, 12, 14, 9, 20, 2, 0, 6, 0), nu = c(5, 22, 44, 18, 45, 10, 8, 15, 9),     # mUPD
                xd = c(1, 4, 7, 3, 6, 0, 0, 1, 0), nd = c(9, 24, 53, 30, 65, 20, 15, 25, 18))      # deletion
quiet <- function(e) suppressWarnings(suppressMessages(e))
line <- function(label, r, tr) {
  p <- predict(r, transf = tr)
  cat(sprintf("%-34s k = %d  %.2f [%.2f; %.2f]  PI %.2f-%.2f  tau2 %.2f\n", label, r$k, p$pred, p$ci.lb, p$ci.ub, p$pi.lb, p$pi.ub, r$tau2))
}
line("prevalence, mUPD", quiet(rma.glmm(measure = "PLO", xi = xu, ni = nu, data = d)), transf.ilogit)
line("prevalence, deletion", quiet(rma.glmm(measure = "PLO", xi = xd, ni = nd, data = d)), transf.ilogit)
or <- function(...) quiet(rma.glmm(measure = "OR", ai = xu, n1i = nu, ci = xd, n2i = nd, data = d, ...))
line("OR, UM.FS (primary)", or(model = "UM.FS"), exp)
line("OR, UM.RS, all studies", or(model = "UM.RS", drop00 = FALSE), exp)
line("OR, REML + Hartung-Knapp, 0.5", quiet(rma(measure = "OR", ai = xu, n1i = nu, ci = xd, n2i = nd, data = d, test = "knha")), exp)
l <- rbind(data.frame(st = d$st, x = d$xu, n = d$nu, sub = "mUPD", age = d$age),
           data.frame(st = d$st, x = d$xd, n = d$nd, sub = "deletion", age = d$age))
l$id <- seq_len(nrow(l))
m <- quiet(lme4::glmer(cbind(x, n - x) ~ sub + I((age - 25) / 10) + (1 | st / id), data = l, family = binomial))
new <- expand.grid(sub = c("deletion", "mUPD"), age = c(15, 25, 35))
new$prevalence <- round(predict(m, new, re.form = NA, type = "response"), 2)
print(new)
cat("metafor", as.character(packageVersion("metafor")), " lme4", as.character(packageVersion("lme4")), "\n")
