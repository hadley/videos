library(httr2)

kagi_videos <- function(query = "Hadley Wickham", sites = NULL) {
  readRenviron(".env.local")
  key <- Sys.getenv("KAGI_API_KEY")
  stopifnot(nzchar(key))
  body <- list(query = query, workflow = "videos")
  if (length(sites)) {
    body$lens <- list(sites_included = as.list(sites))
  }
  pages <- list()
  seen <- character()
  for (page in 1:10) {
    body$page <- page
    response <- request("https://kagi.com/api/v1/search") |>
      req_auth_bearer_token(key) |>
      req_body_json(body) |>
      req_perform() |>
      resp_body_json()
    hits <- response$data$video
    if (!length(hits)) {
      break
    }
    results <- do.call(
      rbind,
      lapply(hits, function(hit) {
        data.frame(title = hit$title, url = hit$url, page = page)
      })
    )
    fresh <- subset(results, !url %in% seen)
    if (!nrow(fresh)) {
      break
    }
    pages[[page]] <- fresh
    seen <- union(seen, fresh$url)
  }
  if (!length(pages)) {
    return(data.frame(title = character(), url = character(), page = integer()))
  }
  do.call(rbind, pages)
}

if (sys.nframe() == 0) {
  searches <- list(
    kagi = kagi_videos(),
    quoted = kagi_videos('"Hadley Wickham"'),
    vimeo = kagi_videos(sites = "vimeo.com")
  )
  for (name in names(searches)) {
    results <- searches[[name]]
    if (nrow(results) > 0L) {
      write.csv(
        results,
        file.path("data/search", paste0(name, ".csv")),
        row.names = FALSE
      )
    }
  }
}
