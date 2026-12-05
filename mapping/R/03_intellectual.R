# Step 5: intellectual structure (Biblioshiny: SYNTHESIS > Intellectual Structure).
source("mapping/R/common.R")
M <- load_collection()

# Co-citation network of cited references: 30 items, Louvain clusters
NetCC <- biblioNetwork(M, analysis = "co-citation", network = "references", sep = ";")
set.seed(1)
P <- networkPlot(NetCC, n = 30, type = "auto", Title = "", size.cex = TRUE, labelsize = 0.7,
                 cluster = "louvain", remove.isolates = TRUE, verbose = FALSE)
export_network(P, "cocit")
deg <- sort(Matrix::diag(NetCC), decreasing = TRUE)
out(data.frame(reference = names(deg)[1:30], citations = unname(deg[1:30])), "cited_references_top")

# Co-citation of cited sources, after normalising the abbreviations (full stops, spaces)
M2 <- metaTagExtraction(M, Field = "CR_SO", sep = ";")
norm <- function(x) trimws(gsub("\\s+", " ", gsub("\\.", "", x)))
M2$CR_SO <- sapply(strsplit(M2$CR_SO, ";"), function(v) paste(norm(v), collapse = ";"))
cs <- sort(table(unlist(strsplit(M2$CR_SO, ";"))), decreasing = TRUE)
out(data.frame(source = names(cs)[1:30], citations = as.integer(cs[1:30])), "cited_sources_top")
NetS <- biblioNetwork(M2, analysis = "co-citation", network = "sources", sep = ";")
set.seed(1)
PS <- networkPlot(NetS, normalize = "association", n = 30, type = "fruchterman", Title = "",
                  size.cex = TRUE, cluster = "louvain", remove.isolates = TRUE, verbose = FALSE)
out(PS$cluster_res[, c("vertex", "cluster")], "cocit_sources_clusters")

# Historiograph: 25 most locally cited papers
H  <- histNetwork(M, min.citations = 1, sep = ";", verbose = FALSE)
set.seed(1)  # histPlot spreads the papers of a year vertically at random
HP <- histPlot(H, n = 25, size = 3, labelsize = 3, verbose = FALSE)
lay <- HP$layout
key <- function(p) toupper(gsub("\\s+", " ", p))
lay$LCS <- H$histData$LCS[match(key(lay$name), key(H$histData$Paper))]
out(lay[, c("name", "x", "y", "cluster", "LCS")], "hist_nodes")
NM <- as.matrix(H$NetMatrix)
sub_ <- NM[match(key(lay$name), key(rownames(NM))), match(key(lay$name), key(colnames(NM)))]
diag(sub_) <- 0
e <- which(sub_ > 0, arr.ind = TRUE)
out(data.frame(citing = lay$name[e[, 1]], cited = lay$name[e[, 2]]), "hist_edges")
out(data.frame(local_citations = sum(H$histData$LCS), papers_cited_locally = sum(H$histData$LCS > 0)),
    "local_citation_stats")
cat("03_intellectual done\n")
