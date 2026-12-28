# What becomes of the published models for Hawaii without the days that nobody labelled?
#   Rscript run.R control DAILY        the 14 published models from the file as it is
#   Rscript run.R without DAILY        those of Hawaii without the days of days.csv
#   Rscript run.R draws DAILY 1 200    those of Hawaii without four other stretches of the same lengths, one line for each draw
#   Rscript run.R variables DAILY 1 200    after the count: the variables, days averaged and deviance of all seven in the same draws
#   Rscript run.R recorders DAILY      without the days of days.csv and without each recorder in turn, the five classes with ENSO
#   Rscript run.R mended DAILY         all 14 from days-mended.csv, without the days nobody labelled. Then the direction off Hawaii, also without Hawaii 10
# DAILY is the folder with Hawaii_counts_finalData.csv and Manawai_counts_finalData.csv (doi 10.5061/dryad.3n5tb2rq4)
source("models.R")
a <- commandArgs(TRUE)
read <- function(site) read.csv(file.path(a[2], paste0(site, "_counts_finalData.csv")))
listed <- function(d) {
  x <- read.csv("days.csv")
  paste(as.integer(gsub("\\D", "", d$dep)), as.Date(d$day - 719529, origin = "1970-01-01")) %in% paste(x$deployment, x$date)
}

enso <- function(r, end = 2) { # detections at an ENSO index of -end over those at +end, the other variables at their means, with 95% interval
  if (is.null(r) || !any(grepl("enso", rownames(r$table)))) return(NULL)
  at <- as.data.frame(t(colMeans(r$means[, VARS])))[c(1, 1), ]
  at$enso <- c(-end, end)
  x <- predict(r$final, at, type = "lpmatrix")
  x <- x[1, ] - x[2, ]
  exp(sum(x * coef(r$final)) + c(0, -1.96, 1.96) * sqrt(drop(t(x) %*% vcov(r$final) %*% x)))
}
line <- function(r, end = 2) {
  e <- enso(r, end)
  paste0(text(r), if (!is.null(e)) sprintf(" | at ENSO -%d over +%d: %.2f (%.2f to %.2f)", end, end, e[1], e[2], e[3]))
}

if (a[1] == "control") {
  for (site in c("Hawaii", "Manawai")) {
    d <- read(site)
    for (k in names(CLASSES)) cat(site, " ", k, ": ", line(suppressWarnings(model(d, CLASSES[[k]]))), "\n", sep = "")
  }
}
if (a[1] == "without") {
  d <- read("Hawaii")
  d <- d[!listed(d), ]
  for (k in names(CLASSES)) cat("Hawaii ", k, ": ", line(suppressWarnings(model(d, CLASSES[[k]]))), "\n", sep = "")
}
if (a[1] == "mended") {
  d <- read.csv("days-mended.csv")
  d <- d[d$labels == "ok", ]
  for (site in c("Hawaii", "Manawai")) for (k in names(CLASSES)) cat(site, " ", k, ": ", line(suppressWarnings(model(d[d$site == site, ], CLASSES[[k]]))), "\n", sep = "")
  for (n in c("all recorders", "without Hawaii 10")) {
    h <- d[d$site == "Hawaii" & (n == "all recorders" | d$dep != "HAWAII10"), ]
    for (k in c("Sb", "Gm", "Md", "Zc", "Ko")) cat("Hawaii, ", n, ", ", k, ": ", line(suppressWarnings(model(h, CLASSES[[k]])), 1), "\n", sep = "")
  }
}
if (a[1] == "recorders") {
  d <- read("Hawaii")
  d <- d[!listed(d), ]
  for (n in unique(d$dep)) {
    r <- lapply(CLASSES[c("Sb", "Gm", "Md", "Zc", "Ko")], function(k) suppressWarnings(model(d[d$dep != n, ], k)))
    kept <- sapply(r, function(m) !is.null(m) && any(grepl("enso", rownames(m$table))))
    cat("without Hawaii ", gsub("\\D", "", n), " (", sum(d$dep == n), " days): ENSO stays in ", sum(kept), " of 5\n", sep = "")
    for (k in names(r)) cat("   ", k, ": ", text(r[[k]]), "\n", sep = "")
  }
}
if (a[1] == "draws" || a[1] == "variables") {
  d <- read("Hawaii")
  d <- d[order(d$day), ]
  for (i in as.integer(a[3]):as.integer(a[4])) {
    set.seed(i)
    out <- listed(d)
    taken <- integer(0)
    for (n in c(34, 43, 24, 47)) {
      first <- Filter(function(k) d$dep[k] == d$dep[k + n - 1] && !any(out[k:(k + n - 1)]), 1:(nrow(d) - n + 1))
      k <- sample(first, 1)
      taken <- c(taken, k:(k + n - 1))
      out[k:(k + n - 1)] <- TRUE
    }
    if (a[1] == "draws") {
      r <- lapply(CLASSES[c("Sb", "Gm", "Md", "Zc", "Ko")], function(k) enso(suppressWarnings(model(d[-taken, ], k))))
      cat(i, sapply(r, function(e) if (is.null(e)) "-" else sprintf("%.3g", e[1])), "\n")
    } else {
      r <- lapply(CLASSES[1:7], function(k) suppressWarnings(model(d[-taken, ], k)))
      cat(i, sapply(r, function(m) sprintf("%s/%d/%.1f", if (length(m$table)) paste(gsub("s\\(|t_dep0|\\)", "", rownames(m$table)), collapse = "+") else "nothing", m$bin, m$deviance)), "\n")
    }
  }
}
