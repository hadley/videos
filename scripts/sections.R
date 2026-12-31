folder <- Sys.glob(Sys.getenv("TALK_DIR", "site/pilot/2016-*"))
index <- read.csv("transcripts/index.csv")
talks <- read.csv("data/talks.csv")
url <- index$url[
  tools::file_path_sans_ext(basename(index$media)) == basename(folder)
]
if (any(talks$url %in% url & talks$type %in% c("interview", "podcast"))) {
  source("scripts/conversation-headings.R", local = TRUE)
} else {
  source("scripts/compare-frames.R", local = TRUE)
  source("scripts/heading-prompt.R", local = TRUE)
  prompt <- heading_prompt
  folder <- Sys.glob(Sys.getenv("TALK_DIR", "site/pilot/2016-*"))
  stopifnot(length(folder) == 1)
  paragraphs <- read.csv(file.path(folder, "paragraphs.csv"))
  # A heading may have been rejected as an illustration. Score before filtering.
  shots <- read.csv(file.path(folder, "screenshots.csv"))
  shots <- shots[order(shots$time), ]
  shots$anchor <- paragraphs$number[pmax(1, findInterval(shots$time, paragraphs$start))]
  shots$probability <- NA_real_
  if (nzchar(Sys.getenv("HEADING_SEED"))) {
    seed <- read.csv(Sys.getenv("HEADING_SEED"))
    shots$probability <- seed$probability[match(shots$time, seed$time)]
  }
  missing_ids <- which(is.na(shots$probability))
  shots$probability[missing_ids] <- vapply(
    missing_ids,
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
}
