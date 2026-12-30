library(httr2)
library(rvest)
library(stringr)
review <- read.csv("data/source/review.csv", colClasses = "character")
accepted <- subset(review, decision == "Yes")
dir.create("cache", showWarnings = FALSE)
fetch <- function(url) {
  path <- file.path("cache", digest::digest(url))
  if (!file.exists(path)) {
    request(url) |> req_timeout(25) |> req_perform(path = path)
  }
  readChar(path, file.size(path), useBytes = TRUE)
}
first <- function(...) {
  values <- c(..., "")
  values[which(!is.na(values) & nzchar(values))[1]] |> str_replace_na("")
}
extract <- function(url) {
  if (startsWith(url, "https://vimeo.com")) {
    v <- jsonlite::fromJSON(fetch(paste0(
      "https://vimeo.com/api/oembed.json?url=",
      url
    )))
    return(c(
      v$title,
      v$description,
      v$author_name,
      v$duration,
      substr(v$upload_date, 1, 10)
    ))
  }
  html <- fetch(sub("[?]uid=.*", "", url))
  doc <- read_html(html)
  meta <- function(name) {
    selector <- sprintf(
      "meta[property='%s'],meta[itemprop='%s'],meta[name='%s']",
      name,
      name,
      name
    )
    html_attr(html_element(doc, selector), "content")
  }
  description <- str_match(html, '"shortDescription":("(?:[^"\\\\]|\\\\.)*")')[,
    2
  ]
  if (!is.na(description)) {
    description <- jsonlite::fromJSON(description)
  }
  c(
    first(meta("og:title"), html_text(html_element(doc, "title"))),
    first(description, meta("og:description"), meta("description")),
    first(str_match(html, '"ownerChannelName":"([^"]+)"')[, 2], meta("author")),
    first(str_match(html, '"lengthSeconds":"([0-9]+)"')[, 2]),
    substr(
      first(
        meta("uploadDate"),
        meta("datePublished"),
        meta("article:published_time")
      ),
      1,
      10
    )
  )
}
results <- lapply(accepted$url, function(url) {
  tryCatch(extract(url), error = function(e) {
    message(url, " ", conditionMessage(e))
    rep("", 5)
  })
})
raw <- as.data.frame(do.call(rbind, results))
names(raw) <- c("original", "description", "channel", "duration", "published")
write.csv(cbind(accepted, raw), "cache/sources.csv", row.names = FALSE)
