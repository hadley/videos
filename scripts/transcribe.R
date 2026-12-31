library(httr2)
vocabulary <- scan(
  text = "RStudio Posit tidyverse ggplot2 dplyr tidyr readr purrr tibble stringr forcats lubridate magrittr rlang vctrs testthat roxygen2 devtools reprex knitr Quarto Shiny CRAN R6 S3 S4 S7 R7 plyr reshape2 ggvis ggplot aes geom_point mutate summarise group_by ggproto RMarkdown tidyselect ggplotly Positron httr2 ellmer tidymodels dbplyr readxl TidyTuesday Hadley Wickham",
  what = "",
  quiet = TRUE
)
transcribe <- function(file, terms = character()) {
  body <- list(
    model = "gemini-3.5-transcribe",
    input = list(list(
      type = "audio",
      mime_type = "audio/mp3",
      data = openssl::base64_encode(readBin(file, "raw", file.size(file)))
    )),
    generation_config = list(
      transcription_config = list(
        custom_vocabulary = unique(c(vocabulary, terms))
      )
    )
  )
  for (attempt in 1:8) {
    response <- request(
      "https://generativelanguage.googleapis.com/v1beta/interactions"
    ) |>
      req_headers("x-goog-api-key" = Sys.getenv("GOOGLE_API_KEY")) |>
      req_body_json(body) |>
      req_timeout(600) |>
      req_error(is_error = function(r) FALSE) |>
      req_perform()
    if (!resp_status(response) %in% c(429, 500, 502, 503, 504)) {
      break
    }
    if (grepl("requests per day", resp_body_string(response), fixed = TRUE)) {
      message("Daily quota reached. Remaining audio is cached.")
      quit(status = 75)
    }
    delay <- stringr::str_match(
      resp_body_string(response),
      "retry in ([0-9]+)s"
    )[, 2]
    retry <- as.numeric(resp_header(response, "retry-after"))
    Sys.sleep(max(2^attempt, retry, as.numeric(delay) + 1, if (is.na(delay)) 60 else 0, na.rm = TRUE))
  }
  if (resp_status(response) >= 400) {
    stop(substr(resp_body_string(response), 1, 400))
  }
  resp_body_json(response)
}

index <- read.csv("recordings/index.csv")
names_map <- read.csv("data/filenames.csv", colClasses = "character")
process <- function(file) {
  id <- tools::file_path_sans_ext(basename(file))
  target <- file.path("recordings", id, "raw.txt")
  dir.create(dirname(target), recursive = TRUE, showWarnings = FALSE)
  if (file.exists(target)) {
    return()
  }
  source_id <- names_map$source_id[match(id, names_map$slug)]
  stopifnot(!is.na(source_id))
  if (source_id == "167119170") {
    source_id <- "zes3xata2d"
  }
  folder <- file.path("cache/audio", source_id)
  dir.create(folder, recursive = TRUE, showWarnings = FALSE)
  if (!file.exists(file.path(folder, "ready"))) {
    status <- system2(
      "ffmpeg",
      c(
        "-nostdin -loglevel error -y -i",
        shQuote(file),
        "-vn -ac 1 -ar 16000 -b:a 40k -f segment -segment_time 2700",
        paste0(folder, "/%03d.mp3")
      )
    )
    stopifnot(status == 0)
    file.create(file.path(folder, "ready"))
  }
  parts <- list.files(folder, pattern = "mp3$", full.names = TRUE)
  stopifnot(length(parts) > 0)
  text <- vapply(
    parts,
    function(part) {
      path <- paste0(part, ".rds")
      if (!file.exists(path)) {
        title <- index$title[index$media == file]
        terms <- strsplit(title, "[^[:alnum:].]+")[[1]]
        result <- transcribe(part, terms[nchar(terms) > 2])
        stopifnot(result$status == "completed")
        saveRDS(result, path)
      }
      result <- readRDS(path)
      paste(
        unlist(lapply(result$steps, function(step) {
          lapply(step$content, function(item) item$text)
        })),
        collapse = "\n"
      )
    },
    character(1)
  )
  empty <- !nzchar(trimws(text))
  # A recording can end just beyond a segment boundary with a quiet tail.
  if (any(empty)) {
    stopifnot(length(parts) > 1, identical(which(unname(empty)), length(parts)))
    stopifnot(
      readRDS(paste0(tail(parts, 1), ".rds"))$usage$total_input_tokens < 50
    )
  }
  temporary <- tempfile(tmpdir = dirname(target))
  writeLines(paste(text, collapse = "\n\n"), temporary)
  stopifnot(file.rename(temporary, target))
  message(id, " ", sum(nchar(text)))
}
if (sys.nframe() == 0) {
  dir.create("recordings", showWarnings = FALSE)
  args <- commandArgs(TRUE)
  stopifnot(length(args) > 0)
  for (slug in args) {
    file <- index$media[tools::file_path_sans_ext(basename(index$media)) == slug]
    stopifnot(length(file) == 1)
    process(file)
  }
}
