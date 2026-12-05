# Step 3: performance analysis (Biblioshiny: Overview, Sources, Authors, Documents, Words).
source("mapping/R/common.R")
M <- load_collection()

res <- biblioAnalysis(M)
s   <- summary(res, k = 20, pause = FALSE, verbose = FALSE)
out(s$MainInformationDF, "main_information")

# Annual production and mean citations per paper of each publication year
ac <- aggregate(TC ~ PY, M, mean); ac$n <- as.vector(table(M$PY))
out(ac, "avgcit")

# Bradford's law and Lotka's law
BR <- bradford(M)
out(BR$table[, c("SO", "Rank", "Freq", "cumFreq", "Zone")], "bradford")
L <- lotka(M)
out(L$AuthorProd, "lotka")
out(data.frame(beta = L$Beta, C = L$C, R2 = L$R2, p_value = L$p.value), "lotka_fit")

# Citations from inside the collection (local citations)
LC <- localCitations(M, sep = ";")
out(head(LC$Papers, 15), "local_cited_docs")
out(head(LC$Authors, 15), "local_cited_authors")

# Reference publication year spectroscopy and the most cited references of the peak years
R <- rpys(M, sep = ";", timespan = c(1950, 2025), graph = FALSE)
out(R$rpysTable, "rpys")
cr <- R$CR[order(-R$CR$Freq), ]
out(head(cr, 30), "rpys_top_references")

# Trend topics (author keywords with the thesaurus)
TT <- fieldByYear(M, field = "DE", timespan = c(2016, 2025), min.freq = 4, n.items = 3,
                  remove.terms = REM, synonyms = SYN, graph = FALSE)
out(TT$df, "trend")

# Countries of the corresponding author (single- and multiple-country publications)
out(s$MostProdCountries, "countries_scp_mcp")
cat("01_performance done\n")
