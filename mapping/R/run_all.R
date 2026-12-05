# Runs the whole science-mapping pipeline from the repository root:
#   Rscript mapping/R/run_all.R
# Input : licensed/analysis/scopus_final_182_cleaned.csv (see mapping/docs/01_data.md)
# Output: results/mapping/*.csv (aggregate tables) and the PRISMA flow diagram.
t0 <- Sys.time()
for (s in c("00_check_input", "01_performance", "02_conceptual", "03_intellectual",
            "04_social", "05_coupling", "06_prisma")) {
  cat("\n==", s, "==\n")
  source(file.path("mapping", "R", paste0(s, ".R")), echo = FALSE)
}
writeLines(capture.output(sessionInfo()), "results/mapping/sessionInfo.txt")
cat("\nall steps done in", round(as.numeric(difftime(Sys.time(), t0, units = "secs"))), "s\n")
