# The models of Ziegenhorn and others 2023 (doi:10.1038/s43247-023-01088-7), with the steps of their masterModellingScript.R
# (M. A. Ziegenhorn, MIT licence, doi:10.5281/zenodo.10011944), without its figures.
suppressMessages({library(mgcv); library(MuMIn)})
CLASSES <- c(Sb = "class4", St = "class7_8", Tt_Pe = "class9", Gm = "class5_6", Md = "class1", Zc = "class2", Ko = "class10", Pc = "class3")
VARS <- c("enso", "pdo", "ssht_dep0", "salt_dep0", "tempt_dep0")
smooths <- function(v) as.formula(paste("pres ~", paste0("s(", v, ", k = 4, bs = 'cr')", collapse = " + ")))

model <- function(d, class, bin = NA) { # bin: how many days are averaged. Their script takes the first lag at which the residuals no longer agree
  d$pres <- round(d[[class]])
  presence <- sum(d$pres > 0)
  if (presence < 100) return(NULL)
  d <- d[order(d$day), ]
  v <- VARS
  m <- gam(smooths(v), family = "nb", data = d)
  repeat { # the variable that the others tell best goes, until none is above 0.6. The script drops NPGO with the first one
    told <- concurvity(m)[2, ]
    if (!any(told > 0.6)) break
    v <- grep("enso|pdo|ssh|temp|sal", v[!grepl(gsub("s\\(|\\)", "", names(which.max(told))), v)], value = TRUE)
    m <- gam(smooths(v), family = "nb", data = d)
  }
  r <- acf(residuals(m), lag.max = 1000, plot = FALSE)$acf
  for (limit in c(0.05, 0.1, 0.2)) if (is.na(bin)) bin <- Position(function(x) x < limit, r)
  d$id <- 0
  first <- 1
  for (k in unique(d$dep)) {
    rows <- grep(k, d$dep)
    last <- first - 1 + length(rows) / bin
    d$id[rows] <- round(seq(first, last, length.out = length(rows)))
    first <- last + 1
  }
  a <- aggregate(d[, c("pres", "day", VARS)], list(id = d$id), mean)
  full <- gam(smooths(v), family = "nb", data = a, na.action = "na.fail")
  all <- as.data.frame(suppressMessages(dredge(full, rank = "AICc")))
  best <- all[1, ]
  terms <- names(best)[2:(which(names(best) == "df") - 1)]
  terms <- terms[!is.na(unlist(best[1, terms]))]
  final <- if (length(terms)) gam(as.formula(paste("pres ~", paste(terms, collapse = " + "))), family = "nb", data = a) else gam(pres ~ 1, family = "nb", data = a)
  s <- summary(final)
  saved <- sapply(v, function(x) min(all$AICc[is.na(all[[grep(x, names(all))]])]) - min(all$AICc)) # what each variable is worth to the best model, in units of AICc
  list(presence = presence, days = nrow(d), bin = bin, rows = nrow(a), deviance = 100 * s$dev.expl, kept = v, saved = saved, table = s$s.table, final = final, means = a)
}

text <- function(r) {
  if (is.null(r)) return("fewer than 100 days")
  t <- r$table
  v <- if (length(t)) paste(sprintf("%s %s (%.2f)", sub("t_dep0", "", gsub("s\\(|\\)", "", rownames(t))), format.pval(t[, "p-value"], digits = 2, eps = 0.001), t[, "edf"]), collapse = ", ") else "nothing"
  sprintf("%d of %d days, bin %d, deviance %.1f%%: %s", r$presence, r$days, r$bin, r$deviance, v)
}
