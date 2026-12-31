source("scripts/compare-frames.R", local = TRUE)
folder <- Sys.glob(Sys.getenv("TALK_DIR", "site/pilot/2016-*"))
preview <- if (nzchar(Sys.getenv("TALK_DIR"))) {
  file.path(folder, "preview.csv")
} else {
  "cache/models-review/preview.csv"
}
dir.create("cache/models-review", showWarnings = FALSE)
paragraphs <- read.csv(file.path(folder, "paragraphs.csv"))
shots <- read.csv(file.path(folder, "screenshots.csv"))
shots <- shots[order(shots$time), ]
shots$anchor <- pmax(1, findInterval(shots$time, paragraphs$start))
picks <- run("joint")
shots$keep <- picks$selected
shots$paragraph <- picks$anchor
write.csv(shots, preview, row.names = FALSE)
