# Shared settings for the science-mapping pipeline.
# Every script is run from the repository root, e.g. `Rscript mapping/R/run_all.R`.
suppressPackageStartupMessages({
  library(bibliometrix)
  library(igraph)
})

INPUT   <- "licensed/analysis/scopus_final_182_cleaned.csv"  # licensed, git-ignored
EIDS    <- "mapping/reference/eids_final_182.txt"
OUT     <- "results/mapping"                                  # public aggregate tables
dir.create(OUT, recursive = TRUE, showWarnings = FALSE)

# Analysis thesaurus (first term = label kept) and stop words, applied to author keywords
SYN <- readLines("mapping/thesaurus_DE.txt")
REM <- readLines("mapping/stopwords_DE.txt")

# Write a table to results/mapping/<name>.csv
out <- function(df, name) {
  write.csv(df, file.path(OUT, paste0(name, ".csv")), row.names = FALSE, fileEncoding = "UTF-8")
  invisible(df)
}

# Load the collection once per R session (cached in .M)
load_collection <- function() {
  if (!exists(".M", envir = .GlobalEnv)) {
    if (!file.exists(INPUT)) stop("Missing ", INPUT, ": see mapping/docs/01_data.md")
    M <- suppressMessages(convert2df(INPUT, dbsource = "scopus", format = "csv"))
    # Fix the record order (by EID): network layouts and ties in rankings depend on it,
    # and a new Scopus export lists the records in its own order.
    M <- M[order(M$UT), ]
    assign(".M", M, envir = .GlobalEnv)
  }
  get(".M", envir = .GlobalEnv)
}

# Nodes (with layout) and edges of a bibliometrix networkPlot object
export_network <- function(P, name) {
  g <- P$graph
  out(data.frame(name = V(g)$name, x = P$layout[, 1], y = P$layout[, 2], size = V(g)$size,
                 cluster = V(g)$community, deg = V(g)$deg), paste0(name, "_nodes"))
  out(as_data_frame(g, what = "edges")[, c("from", "to", "num")], paste0(name, "_edges"))
}
