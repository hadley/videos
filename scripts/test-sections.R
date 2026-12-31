# Run with Rscript scripts/test-sections.R for batches or SINGLE=yes for individual slides.
source("scripts/heading-prompt.R")
source("scripts/compare-frames.R", local = TRUE)
prompts <- c(
  direct = "Is the slide a section heading?",
  purpose = "Is the main purpose of this slide to announce a new section of the talk? A section heading names the topic that follows. Exclude the talk title, agenda and slides that mainly explain or demonstrate something.",
  structure = heading_prompt
)
samples <- list(
  '2011' = list(
    times = c(122, 128, 194, 374, 723, 747, 764, 1907, 3359, 3507),
    yes = 747
  ),
  '2007' = list(
    times = c(17, 33, 60, 94, 112, 138, 166, 192, 219, 299),
    yes = c(94, 166)
  ),
  '2016' = list(times = NULL, yes = c(253, 813, 825, 1579, 1708, 2513))
)
prompts <- c(
  prompts,
  combined = paste(
    "Is this slide a section heading?",
    "Its main message should be the name of the next part of the talk.",
    "A short subtitle or illustration is fine.",
    "Exclude the title of the whole talk, agendas, credits, and slides that explain a point, show data or demonstrate code."
  )
)
for (year in names(samples)) {
  folder <- Sys.glob(paste0("site/pilot/", year, "-*"))
  paragraphs <- read.csv(file.path(folder, "paragraphs.csv"))
  sample <- samples[[year]]
  if (year == "2016") {
    shots <- subset(read.csv("cache/models-review/preview.csv"), keep)
  } else {
    shots <- read.csv(file.path(folder, "screenshots.csv"))
    shots <- shots[match(sample$times, shots$time), ]
  }
  shots$anchor <- pmax(1, findInterval(shots$time, paragraphs$start))
  result <- data.frame(time = shots$time, expected = shots$time %in% sample$yes)
  indices <- seq_len(nrow(shots))
  if (Sys.getenv("SINGLE") == "yes") {
    if (year == "2016") {
      shots <- read.csv("cache/models-review/preview.csv")
      shots <- subset(
        shots,
        time %in%
          c(8, 253, 813, 825, 1579, 1708, 1740, 2513, 2519, 3066, 3096, 3721)
      )
    }
    prompt <- prompts[[Sys.getenv("VARIANT", "structure")]]
    result <- data.frame(
      time = shots$time,
      expected = shots$time %in% sample$yes
    )
    result$single <- vapply(
      seq_len(nrow(shots)),
      function(i) ask(i, i, "section", image_only = TRUE),
      numeric(1)
    )
    stopifnot(is.numeric(result$single), !anyNA(result))
    write.csv(
      result,
      paste0(
        "cache/compare/single-",
        Sys.getenv("VARIANT", "structure"),
        "-",
        year,
        ".csv"
      ),
      row.names = FALSE
    )
    print(subset(result, expected | single >= .5))
    next
  }
  for (n in names(prompts)) {
    prompt <- prompts[[n]]
    for (ids in split(indices, ceiling(indices / 10))) {
      context <- unique(c(max(1, ids[1] - 1), ids))
      scores <- ask(context, ids, "section")
      result[ids, n] <- scores[paste0("section", ids)]
    }
    stopifnot(!anyNA(result))
    write.csv(
      result,
      paste0("cache/compare/headings-", year, ".csv"),
      row.names = FALSE
    )
    print(c(
      year,
      n,
      TP = sum(result$expected & result[[n]] >= .5),
      FP = sum(!result$expected & result[[n]] >= .5)
    ))
  }
  print(result[result$expected | apply(result[names(prompts)], 1, max) >= .5, ])
}
