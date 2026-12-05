# Step 6: social structure (Biblioshiny: SYNTHESIS > Social Structure).
source("mapping/R/common.R")
M <- load_collection()

# Author collaboration on all papers: connected components
NetA <- biblioNetwork(M, analysis = "collaboration", network = "authors", sep = ";")
gA <- graph_from_adjacency_matrix(NetA, mode = "undirected", weighted = TRUE, diag = FALSE)
cA <- components(gA)
nau <- sapply(strsplit(M$AU, ";"), length)

# Network figure without the one hyper-authored paper (51 authors)
Ms <- M[nau <= 15, ]
NetA2 <- biblioNetwork(Ms, analysis = "collaboration", network = "authors", sep = ";")
gB <- graph_from_adjacency_matrix(NetA2, mode = "undirected", weighted = TRUE, diag = FALSE)
cB <- components(gB)
out(data.frame(authors = vcount(gA), components = cA$no, largest = max(cA$csize),
               papers_over_15_authors = sum(nau > 15), max_authors = max(nau),
               authors_without = vcount(gB), largest_without = max(cB$csize)), "collab_stats")
set.seed(3)
PAu <- networkPlot(NetA2, n = 40, type = "fruchterman", Title = "", size.cex = TRUE,
                   cluster = "louvain", remove.isolates = TRUE, verbose = FALSE)
export_network(PAu, "collab")

# Country collaboration (all authors' countries)
M3 <- metaTagExtraction(M, Field = "AU_CO", sep = ";")
NetC <- biblioNetwork(M3, analysis = "collaboration", network = "countries", sep = ";")
gc <- graph_from_adjacency_matrix(NetC, mode = "undirected", weighted = TRUE, diag = FALSE)
el <- as_data_frame(gc); el <- el[order(-el$weight), ]
out(el, "country_links")
co <- sort(table(unlist(lapply(strsplit(M3$AU_CO, ";"), unique))), decreasing = TRUE)
out(data.frame(country = names(co), papers = as.integer(co)), "countries_all_authors")
out(data.frame(countries = vcount(gc), with_international_links = sum(degree(gc) > 0)), "country_stats")
cat("04_social done\n")
