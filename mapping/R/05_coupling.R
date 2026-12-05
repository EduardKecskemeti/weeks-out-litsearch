# Step 7: bibliographic coupling of documents (Biblioshiny: SYNTHESIS > Coupling).
source("mapping/R/common.R")
M <- load_collection()
NetCp <- biblioNetwork(M, analysis = "coupling", network = "references", sep = ";")
set.seed(1)
PC <- networkPlot(NetCp, normalize = "salton", n = 60, type = "fruchterman", Title = "",
                  size.cex = TRUE, cluster = "louvain", remove.isolates = TRUE, verbose = FALSE)
export_network(PC, "coupling")
out(data.frame(nodes = vcount(PC$graph), clusters = length(unique(V(PC$graph)$community)),
               modularity = PC$modularity), "coupling_stats")
cat("05_coupling done\n")
