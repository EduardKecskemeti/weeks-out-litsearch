# Helpers shared by the pages: read a table written by the R pipeline and print it.
RES <- "../results/mapping"
rt <- function(name) read.csv(file.path(RES, paste0(name, ".csv")), check.names = FALSE, stringsAsFactors = FALSE)
rtsv <- function(path) read.delim(path, check.names = FALSE, stringsAsFactors = FALSE, quote = "")
kt <- function(df, ...) knitr::kable(df, format = "html", row.names = FALSE, table.attr = 'class="table table-sm"', ...)
fig <- function(name, alt) cat(sprintf('<img src="assets/%s.svg" alt="%s" style="width:100%%">', name, alt))
