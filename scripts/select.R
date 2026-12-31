library(httr2)
model <- "gpt-6-luna"
select_frames <- function(folder, paragraphs, times) {
  content <- list(list(
    type = "input_text",
    text = paste(
      "Illustrate this talk. Shared transcript with paragraph numbers:",
      paste(paragraphs$number, paragraphs$text, collapse = "\n"),
      sep = "\n"
    )
  ))
  for (t in times) {
    path <- file.path(folder, "images", sprintf("%05d.jpg", t))
    encoded <- openssl::base64_encode(readBin(path, "raw", file.size(path)))
    content <- c(
      content,
      list(
        list(type = "input_text", text = paste("Frame", t)),
        list(
          type = "input_image",
          image_url = paste0("data:image/jpeg;base64,", encoded)
        )
      )
    )
  }
  choices <- c(
    list(list(value = "none")),
    lapply(paragraphs$number, function(n) list(value = paste0("paragraph_", n)))
  )
  questions <- lapply(times, function(t) {
    list(
      type = "choice",
      name = paste0("frame_", t),
      choices = choices,
      instructions = paste(
        "Where should frame",
        t,
        "appear? Assess this slide independently.",
        "What would a reader miss if they only had the spoken words? Keep any distinct visual that adds detail, evidence, humor or a visual metaphor, even if the speaker never describes it.",
        "Look for unspoken wording in quotes, comments, URLs, labels, numbers, code, charts and differences between similar screens. Keep both sides of comparisons. A reference such as 'here' often needs an image.",
        "Choose the closest relevant paragraph even if another image belongs there too. Prefer inclusion when uncertain. Choose none for an identical repeat, a transition, a speaker-only shot, or a visual that adds nothing. For true repeats prefer the clearest frame."
      )
    )
  })
  body <- list(
    model = model,
    input = list(list(role = "user", content = content)),
    questions = questions
  )
  path <- file.path("cache/decisions", paste0(digest::digest(body), ".json"))
  if (!file.exists(path)) {
    response <- request("https://api.openai.com/v1/decisions") |>
      req_auth_bearer_token(Sys.getenv("OPENAI_API_KEY")) |>
      req_body_json(body) |>
      req_timeout(120) |>
      req_error(is_error = function(r) FALSE) |>
      req_perform()
    if (resp_status(response) >= 400) {
      stop(substr(resp_body_string(response), 1, 350))
    }
    writeBin(resp_body_raw(response), path)
  }
  jsonlite::read_json(path)$answers
}

review <- function(folder) {
  paragraphs <- read.csv(file.path(folder, "paragraphs.csv"))
  shots <- read.csv(file.path(folder, "screenshots.csv"))
  if (
    file.exists(file.path(folder, "images", "02002.jpg")) &&
      !2002 %in% shots$time
  ) {
    shots <- rbind(
      shots,
      transform(
        shots[1, ],
        image = "images/02002.jpg",
        time = 2002,
        paragraph = 83
      )
    )
    shots <- shots[!duplicated(shots$time), ]
  }
  shots <- shots[order(shots$time), ]
  groups <- split(paragraphs$number, ceiling(paragraphs$number / 4))
  decisions <- list()
  for (ids in groups) {
    group <- paragraphs[ids, ]
    start <- if (min(ids) == 1) 0 else min(group$start)
    end <- if (max(ids) == nrow(paragraphs)) Inf else max(group$end)
    times <- shots$time[shots$time >= start & shots$time < end]
    group <- paragraphs[
      paragraphs$number %in% c(ids, min(ids) - 1, max(ids) + 1),
    ]
    if (!length(times)) {
      next
    }
    chunks <- split(times, ceiling(seq_along(times) / 12))
    for (chunk in chunks) {
      answers <- select_frames(folder, group, chunk)
      for (a in answers) {
        if (a$type != "choice") {
          stop("Unexpected answer: ", a$type)
        }
        if (a$choice == "none") {
          next
        }
        t <- as.integer(sub("frame_", "", a$name))
        n <- as.integer(sub("paragraph_", "", a$choice))
        stopifnot(t %in% chunk, n %in% group$number)
        distance <- max(paragraphs$start[n] - t, t - paragraphs$end[n], 0)
        if (distance <= 25) {
          decisions[[length(decisions) + 1]] <- data.frame(
            time = t,
            paragraph = n,
            confidence = a$confidence
          )
        }
      }
    }
  }
  out <- data.frame(
    time = integer(),
    paragraph = integer(),
    confidence = double()
  )
  if (length(decisions)) {
    out <- do.call(rbind, decisions)
    out <- out[order(-out$confidence), ]
    out <- out[!duplicated(out$time), ]
    out <- out[order(out$time), ]
  }
  write.csv(out, file.path(folder, "decisions.csv"), row.names = FALSE)
  message(folder, ": ", nrow(out))
}

if (sys.nframe() == 0) {
  for (folder in Sys.glob("site/pilot/20*-*")) {
    review(folder)
  }
}
