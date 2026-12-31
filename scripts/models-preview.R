source("scripts/compare-frames.R", local=TRUE)
folder <- Sys.glob("site/pilot/2016-*")
paragraphs <- read.csv(file.path(folder,"paragraphs.csv"))
shots <- read.csv(file.path(folder,"screenshots.csv"))
shots <- shots[order(shots$time),]
shots$anchor <- pmax(1,findInterval(shots$time,paragraphs$start))
if (!file.exists("cache/models-review/preview.csv")) run("joint")
picks <- read.csv("cache/compare/joint.csv")
shots$keep <- picks$selected
shots$paragraph <- picks$anchor
write.csv(shots,"cache/models-review/preview.csv",row.names=FALSE)
