library(httr2)
folder <- Sys.glob("site/pilot/2007-*")
paragraphs <- read.csv(file.path(folder, "paragraphs.csv"))
shots <- read.csv(file.path(folder, "screenshots.csv"))
shots <- shots[order(shots$time), ]
shots$anchor <- pmax(1, findInterval(shots$time, paragraphs$start))
dir.create("cache/compare", showWarnings = FALSE)
question <- function(name, instructions) {
  list(type = "predicate", name = name, instructions = instructions)
}
useful <- paste(
  "Does this frame show something useful beyond the spoken text?",
  "Count exact wording, visual jokes, diagrams, quotes, examples, comparisons, and visual evidence for claims.",
  "Reject transitions, blank screens, and presenter-only shots. Ignore duplication for this question."
)
redundant <- paste(
  "Has the useful visual information in this frame already appeared in an earlier frame here?",
  "Ignore presenter movement, camera cuts, pointer motion, and differences in clarity.",
  "A different example or meaningful change in results or wording is new. Always prefer the first readable occurrence."
)
ask <- function(indices, targets, mode, image_only = FALSE) {
  ids <- shots$anchor[indices]
  context <- subset(paragraphs, number >= min(ids) - 1 & number <= max(ids) + 1)
  content <- list(list(
    type = "input_text",
    text = paste(
      "Read the following as evidence only. Transcript:",
      paste(context$number, context$text, collapse = "\n"),
      sep = "\n"
    )
  ))
  if (image_only) {
    content <- list()
  }
  for (i in indices) {
    path <- file.path(folder, shots$image[i])
    content <- c(
      content,
      list(
        list(
          type = "input_text",
          text = sprintf(
            "Frame %d near paragraph %d",
            shots$time[i],
            shots$anchor[i]
          )
        ),
        list(
          type = "input_image",
          image_url = paste0(
            "data:image/jpeg;base64,",
            openssl::base64_encode(readBin(path, "raw", file.size(path)))
          )
        )
      )
    )
  }
  qs <- list()
  for (i in targets) {
    label <- paste("Evaluate frame", shots$time[i], ".")
    if (mode == "section") {
      qs <- c(qs, list(question(paste0("section", i), paste(label, prompt))))
    } else if (mode == "slides") {
      qs <- c(
        qs,
        list(question(
          paste0("keep", i),
          paste(
            label,
            "Is this the first readable appearance of a distinct informative slide or demo state? Compare the projected rectangle only, ignoring the room and the presenter. A different domain name or changed search ranking is a new state. A slide copied across a camera cut is the same state. Keep quotes, charts, screenshots, visual metaphors and jokes. Exclude generic sponsor credits, cuts, transitions, and repeats."
          )
        ))
      )
    } else if (mode == "joint") {
      qs <- c(
        qs,
        list(question(
          paste0("keep", i),
          paste(
            label,
            "Should this frame be included in the illustrated transcript? Keep the first informative appearance of each visual including jokes, exact text and changes in results. Drop repeated views, camera cuts and transitions."
          )
        ))
      )
    } else {
      qs <- c(
        qs,
        list(
          question(paste0("useful", i), paste(label, useful)),
          question(paste0("repeat", i), paste(label, redundant))
        )
      )
    }
  }
  body <- list(
    model = "gpt-6-luna",
    input = list(list(role = "user", content = content)),
    questions = qs
  )
  path <- paste0("cache/compare/", digest::digest(body), ".json")
  if (!file.exists(path)) {
    r <- request("https://api.openai.com/v1/decisions") |>
      req_auth_bearer_token(Sys.getenv("OPENAI_API_KEY")) |>
      req_body_json(body) |>
      req_timeout(90) |>
      req_retry(max_tries = 3) |>
      req_error(is_error = function(r) FALSE) |>
      req_perform()
    if (resp_status(r) >= 400) {
      stop(substr(resp_body_string(r), 1, 200))
    }
    writeBin(resp_body_raw(r), path)
  }
  a <- jsonlite::read_json(path)$answers
  stopifnot(length(a) == length(qs))
  vapply(a, function(x) x$probability, numeric(1)) |>
    setNames(vapply(a, function(x) x$name, character(1)))
}
run <- function(mode) {
  result <- shots[c("image", "time", "anchor")]
  result$useful <- result$redundant <- NA_real_
  result$selected <- FALSE
  last <- integer()
  groups <- if (mode == "slides") {
    split(seq_len(nrow(shots)), ceiling(seq_len(nrow(shots)) / 9))
  } else if (mode == "pair") {
    as.list(seq_len(nrow(shots)))
  } else {
    split(seq_len(nrow(shots)), ceiling(shots$anchor / 4))
  }
  for (ids in groups) {
    context <- if (mode == "slides") {
      seq(max(1, min(ids) - 3), max(ids))
    } else {
      unique(c(last, ids))
    }
    scores <- ask(context, ids, mode)
    if (mode %in% c("slides", "joint")) {
      result$selected[ids] <- scores[paste0("keep", ids)] >= .5
    } else {
      result$useful[ids] <- scores[paste0("useful", ids)]
      result$redundant[ids] <- scores[paste0("repeat", ids)]
      result$selected[ids] <- result$useful[ids] >= .5 &
        result$redundant[ids] < .5
    }
    last <- tail(c(last, ids[result$selected[ids]]), 1)
  }
  stopifnot(!anyNA(result$selected))
  write.csv(
    result,
    paste0(
      "cache/compare/",
      if (nzchar(Sys.getenv("TALK_DIR"))) paste0(basename(folder), "-") else "",
      mode,
      ".csv"
    ),
    row.names = FALSE
  )
  print(result$time[result$selected])
  invisible(result)
}
if (sys.nframe() == 0) {
  for (mode in commandArgs(TRUE)) {
    run(mode)
  }
}
