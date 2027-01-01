# Keep one record per successful request, even when a later stage fails.
record_usage <- function(path, stage, model, input, output, cached = 0) {
  folder <- Sys.getenv("TALK_DIR")
  if (!nzchar(folder)) return(invisible(NULL))
  dest <- file.path(folder, "usage")
  dir.create(dest, recursive = TRUE, showWarnings = FALSE)
  usage <- data.frame(stage, model, input, output, cached)
  write.csv(usage, file.path(dest, paste0(basename(path), ".csv")), row.names = FALSE)
}

record_terra <- function(chat, path, stage, model) {
  tokens <- chat$get_tokens()
  record_usage(path, stage, model, sum(tokens$input), sum(tokens$output),
               sum(tokens$cached_input))
}
