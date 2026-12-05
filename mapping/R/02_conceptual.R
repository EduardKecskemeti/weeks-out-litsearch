# Step 4: conceptual structure (Biblioshiny: SYNTHESIS > Conceptual Structure).
source("mapping/R/common.R")
M <- load_collection()

# Thematic map: author keywords, 250 words, min. frequency 3, walktrap clustering
set.seed(1)
TM <- thematicMap(M, field = "DE", n = 250, minfreq = 3, stemming = FALSE, size = 0.5, n.labels = 3,
                  repel = TRUE, remove.terms = REM, synonyms = SYN, cluster = "walktrap")
out(TM$clusters[, c("name", "freq", "n", "rcentrality", "rdensity", "centrality", "density")], "thematic_map")
out(TM$words[, c("Words", "Occurrences", "Cluster", "Cluster_Label")], "thematic_map_words")
out(data.frame(modularity = TM$modularity, origin_x = TM$axisOrigin[1], origin_y = TM$axisOrigin[2]),
    "thematic_map_stats")

# Thematic evolution: periods 2016-2020, 2021-2022, 2023-2025
set.seed(1)
TE <- thematicEvolution(M, field = "DE", years = c(2020, 2022), n = 250, minFreq = 2, size = 0.5,
                        n.labels = 1, repel = TRUE, remove.terms = REM, synonyms = SYN, cluster = "walktrap")
out(TE$Nodes[, c("id", "name", "group", "slice")], "te_nodes")
out(TE$Edges[, c("from", "to", "Inclusion", "Inc_Weighted", "Stability")], "te_edges")
out(do.call(rbind, lapply(seq_along(TE$TM), function(i)
  data.frame(period = i, TE$TM[[i]]$clusters[, c("name", "freq")]))), "te_freq")

# Factorial analysis: multiple correspondence analysis, terms in >= 4 papers, k chosen automatically
set.seed(1)
CS <- conceptualStructure(M, field = "DE", method = "MCA", minDegree = 4, clust = "auto", k.max = 8,
                          stemming = FALSE, labelsize = 8, documents = 10, graph = FALSE,
                          remove.terms = REM, synonyms = SYN)
wd <- CS$km.res$data.clust; wd$term <- rownames(wd)
out(wd, "mca_terms")
eig <- as.data.frame(CS$res$eig[1:5, ]); eig$dim <- 1:5
out(eig, "mca_eig")
cat("02_conceptual done\n")
