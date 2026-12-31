source("scripts/compare-frames.R", local = TRUE)
source("scripts/heading-prompt.R", local = TRUE)
prompt <- heading_prompt
folder <- Sys.glob(Sys.getenv("TALK_DIR", "site/pilot/2016-*"))
stopifnot(length(folder) == 1)
paragraphs <- read.csv(file.path(folder, "paragraphs.csv"))
# A heading may have been rejected as an illustration. Score before filtering.
shots <- read.csv(file.path(folder, "screenshots.csv"))
shots <- shots[order(shots$time), ]
shots$anchor <- pmax(1, findInterval(shots$time, paragraphs$start))
shots$probability <- vapply(
  seq_len(nrow(shots)),
  function(i) ask(i, i, "section", image_only = TRUE),
  numeric(1)
)
stopifnot(!anyNA(shots$probability))
results <- shots[c("time", "paragraph", "probability", "caption")]
write.csv(
  results,
  file.path("cache/compare", paste0(basename(folder), "-sections.csv")),
  row.names = FALSE
)
print(subset(results, probability >= .5))
source("scripts/insert-sections.R", local = TRUE)
