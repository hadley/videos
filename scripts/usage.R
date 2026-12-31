# Report only usage preserved by the providers in local response caches.
map <- read.csv("data/filenames.csv", colClasses="character")
jobs <- readLines("scripts/first.txt")
ids <- c("OwwYfxB8CA0","bzUmK0Y07ck","1ZrjWKcG1C4","18ZL1BvjyPQ","rFE86rbBPw8")
results <- list()
for (id in ids) {
  parts <- list.files(file.path("cache/audio",id),pattern="mp3.rds$",full.names=TRUE)
  for (part in parts) {
    u <- readRDS(part)$usage
    results[[part]] <- data.frame(slug=map$slug[map$source_id==id],model="gemini-3.5-transcribe",
      stage=basename(part),input=u$total_input_tokens,output=u$total_output_tokens)
  }
}
for (slug in jobs) {
  folder <- file.path("cache/previews",slug)
  paths <- list.files(folder,pattern="^terra-.*rds$",full.names=TRUE)
  tokens <- do.call(rbind,lapply(paths,function(path)readRDS(path)$usage))
  results[[slug]] <- data.frame(slug,model="gpt-6.1-terra",stage="proof",
    input=sum(tokens$input+tokens$cached_input),output=sum(tokens$output))
  path <- file.path(folder,"decisions-usage.csv")
  if (file.exists(path)) {
    x <- unique(read.csv(path,header=FALSE))
    results[[path]] <- data.frame(slug,model="gpt-6-luna",stage="decisions",
      input=sum(x$V2),output=sum(x$V3))
  }
}
usage <- do.call(rbind,results)
write.csv(usage,"cache/previews/usage.csv",row.names=FALSE)
print(aggregate(cbind(input,output)~model,usage,sum))
