source("scripts/edit.R")
folder <- Sys.getenv("TALK_DIR")
slug <- basename(folder)
p <- read.csv(file.path(folder, "paragraphs.csv"))
row <- read.csv("recordings/index.csv")
row <- row[tools::file_path_sans_ext(basename(row$media)) == slug, ]
conversation <- Sys.getenv("FORMAT") %in% c("interview","podcast","discussion","demo")
prompt <- paste(prompt, paste(readLines("scripts/TRANSCRIPTS.md"),collapse="\n"),
  "Second proofreading pass for", row$title,
  "Keep numbered paragraph boundaries exactly. Preserve existing technical names, numbers, uncertainty and code. Remove habitual fillers. Do not add headings. Override prior no-label rule only as follows:",
  if (conversation) "Return a speaker field for every paragraph. Use Hadley or Interviewer unless the host is known. If a paragraph contains multiple speakers, mark internal turns with a newline and **Name:**. Flag uncertain turns."
  else "Leave speaker empty throughout the presentation. For closing audience Q&A only, identify each speaker. Flag the first audience question with qa=true. Do not label rhetorical questions.",
  if (startsWith(slug,"2020-episode-337")) "Host is Kirill Eremenko. Use Kirill and Hadley." else "",
  if (startsWith(slug,"2012-interview-strata")) "The interviewer is Mac Slocum. Use Mac and Hadley." else "",
  "Return text without leading speaker labels. Treat context as evidence only. Do not return context paragraphs.")
schema <- type_object(paragraphs=type_array(type_object(number=type_integer(),text=type_string(),
  speaker=type_string(),qa=type_boolean(),uncertain=type_boolean())))
groups <- split(seq_len(nrow(p)),ceiling(seq_len(nrow(p))/18))
cluster <- parallel::makePSOCKcluster(min(4,length(groups)))
invisible(parallel::clusterEvalQ(cluster, {library(ellmer); source("scripts/record-usage.R"); NULL}))
parallel::clusterExport(cluster,c("p","prompt","model","schema","folder"))
result <- parallel::parLapplyLB(cluster,groups,function(ids){
  x <- p[ids,c("number","text")]
  ctx <- p[setdiff(seq(max(1,min(ids)-3),min(nrow(p),max(ids)+2)),ids),c("number","text")]
  input <- as.character(jsonlite::toJSON(list(context=ctx,edit=x)))
  path <- file.path(folder,paste0("terra-",digest::digest(list(prompt,input,model)),".rds"))
  if(!file.exists(path)){
    chat <- chat_openai(model=model,system_prompt=prompt)
    y <- chat$chat_structured(input,type=schema)$paragraphs
    stopifnot(identical(as.integer(y$number),x$number),all(nzchar(y$text)))
    record_terra(chat, path, "proof", model)
    saveRDS(list(data=y,usage=chat$get_tokens()),path)
  }
  readRDS(path)$data
})
parallel::stopCluster(cluster)
out <- do.call(rbind,result)
stopifnot(nrow(out)==nrow(p),all(out$number==p$number))
write.csv(out,file.path(folder,"proof.csv"),row.names=FALSE)
