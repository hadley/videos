source("scripts/record-usage.R", local=TRUE)
library(httr2)
folder <- Sys.getenv("TALK_DIR")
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
    } else if (mode == "interview") {
      qs <- c(
        qs,
        list(
          question(
            paste0("together", i),
            paste(
              label,
              "Would this make a clear introduction to the interview participants? Require both interviewer and guest visibly in the same frame, including split screen. Prefer a natural exchange with faces clearly visible. Reject close-ups of one person, blinks, motion blur and transitions."
            )
          ),
          question(
            paste0("solo", i),
            paste(
              label,
              "Is this a clear natural portrait of a single interview participant with an unobstructed face and a good expression? Exclude blinks, motion blur and transitions."
            )
          ),
          question(
            paste0("visual", i),
            paste(
              label,
              "Does this show new substantive visual material such as a chart, slide or software demonstration? Exclude views of the speakers, name banners, logos and camera cuts."
            )
          )
        )
      )
    } else if (mode == "other_participant") {
      qs <- c(
        qs,
        list(question(
          paste0("other", i),
          paste(
            label,
            "Does this show the other participant in this interview, compared to the first image? A new camera angle on the same speaker does not count."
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
            "Does this show a readable slide, example, diagram, code or result worth including in the transcript? Keep distinct examples and completed steps. Reject presenter-only shots, transitions and duplicates. Prefer a completed slide to its partial builds."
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
    usage <- resp_body_json(r)$usage
    record_usage(path, if (mode == "section") "sections" else "select", body$model,
                 usage$input_tokens, usage$output_tokens)
    writeBin(resp_body_raw(r), path)
  }
  response <- jsonlite::read_json(path)
  if (nzchar(Sys.getenv("TALK_DIR"))) {
    write(paste(basename(path), response$usage$input_tokens, response$usage$output_tokens, sep=","),
          file.path(folder, "decisions-usage.csv"), append=TRUE)
  }
  a <- response$answers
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
  } else if (mode == "joint") {
    split(seq_len(nrow(shots)), ceiling(seq_len(nrow(shots)) / 6))
  } else if (mode == "pair") {
    as.list(seq_len(nrow(shots)))
  } else {
    split(seq_len(nrow(shots)), ceiling(shots$anchor / 4))
  }
  for (ids in groups) {
    context <- if (mode == "slides") {
      seq(max(1, min(ids) - 3), max(ids))
    } else {
      if (mode == "joint") {
        nearby <- seq(max(1, min(ids) - 2), min(nrow(shots), max(ids) + 2))
        sort(unique(c(last, nearby)))
      } else {
        unique(c(last, ids))
      }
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
    last <- tail(c(last, ids[result$selected[ids]]), if (mode == "joint") 2 else 1)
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
