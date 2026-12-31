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
index <- read.csv("transcripts/index.csv")
talks <- read.csv("data/talks.csv")
url <- index$url[
  tools::file_path_sans_ext(basename(index$media)) == basename(folder)
]
if (any(talks$url %in% url & talks$type %in% c("interview", "podcast"))) {
  ids <- which(shots$time >= paragraphs$start[1])
  groups <- split(ids, ceiling(seq_along(ids) / 6))
  scores <- do.call(
    c,
    unname(lapply(groups, function(g) {
      ask(g, g, "interview", image_only = TRUE)
    }))
  )
  # Prefer reviewed Markdown headings, then the automatically proposed topics.
  md <- file.path("transcripts/markdown", paste0(basename(folder), ".md"))
  blocks <- strsplit(paste(readLines(md), collapse = "\n"), "\n\n")[[1]][-1]
  is_heading <- startsWith(blocks, "## ")
  starts <- cumsum(!is_heading)[is_heading] + 1L
  if (!length(starts)) {
    path <- file.path(folder, "sections.csv")
    if (!file.exists(path)) {
      path <- file.path(folder, "sections.auto.csv")
    }
    if (file.exists(path)) starts <- read.csv(path)$paragraph
  }
  together <- scores[paste0("together", ids)]
  solo <- scores[paste0("solo", ids)]
  visual <- scores[paste0("visual", ids)]
  stopifnot(!anyNA(c(together, solo, visual)))
  shots$keep <- FALSE
  prefer_pair <- TRUE
  section <- findInterval(shots$anchor[ids], starts)
  # Without headings, aim for one participant shot every 12 minutes.
  if (!length(starts)) {
    section <- floor((shots$time[ids] - paragraphs$start[1]) / 720) + 1
  }
  for (g in split(seq_along(ids), section)) {
    if (section[g[1]] == 0) {
      next
    }
    usable <- g[pmax(solo[g], together[g], visual[g]) >= .65]
    if (!length(usable)) {
      next
    }
    preferred <- if (prefer_pair) together else solo
    quality <- pmax(solo, together, visual) + .25 * preferred + .35 * visual
    picked <- usable[which.max(quality[usable])]
    shots$keep[ids[picked]] <- TRUE
    prefer_pair <- together[picked] < solo[picked]
  }
  print(shots$time[shots$keep])
} else {
  shots$keep <- run("joint")$selected
}
shots$paragraph <- shots$anchor
write.csv(shots, preview, row.names = FALSE)
