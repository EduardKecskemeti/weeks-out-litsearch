# Step 2: check that the input file is the collection the paper was built on.
source("mapping/R/common.R")
M <- load_collection()
ref <- read.delim("mapping/reference/reference_values.tsv", stringsAsFactors = FALSE)

eids <- readLines(EIDS)
have <- tolower(M$UT)                                   # bibliometrix keeps the EID in UT (upper case)
stopifnot("records are not the 182 of the final set" = setequal(have, eids))

got <- c(
  documents  = nrow(M),
  sources    = length(unique(M$SO)),
  first_year = min(M$PY), last_year = max(M$PY),
  articles   = sum(M$DT == "ARTICLE"), conference_papers = sum(M$DT == "CONFERENCE PAPER"),
  reviews    = sum(M$DT == "REVIEW"),  book_chapters = sum(M$DT == "BOOK CHAPTER"),
  records_with_references = sum(!is.na(M$CR) & M$CR != ""),
  total_citations = sum(M$TC)
)
chk <- data.frame(value = names(got), expected = ref$expected[match(names(got), ref$value)], got = unname(got))
chk$ok <- chk$expected == chk$got
out(chk, "input_check")
print(chk, row.names = FALSE)
# Citation counts grow after the export date (7 Nov 2026); everything else must match.
fixed <- chk$value != "total_citations"
if (!all(chk$ok[fixed])) stop("input differs from the reference values")
if (!chk$ok[!fixed]) message("note: citation counts differ from the 7 Nov 2026 export; citation-based results will differ")
cat("input check passed\n")
