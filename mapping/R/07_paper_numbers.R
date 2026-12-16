# Step 9: recompute every number quoted in the text of the paper and compare it with the
# value printed there. Writes results/mapping/paper_numbers.csv and stops if one differs.
source("mapping/R/common.R")
M <- load_collection()
T <- function(n) read.csv(file.path(OUT, paste0(n, ".csv")), stringsAsFactors = FALSE, check.names = FALSE)
chk <- list()
add <- function(section, claim, paper, value) chk[[length(chk) + 1]] <<- data.frame(
  section = section, claim = claim, paper = as.character(paper), recomputed = as.character(value),
  ok = isTRUE(all.equal(as.numeric(paper), as.numeric(value))))
r1 <- function(x) round(x, 1)

mi <- T("main_information"); g <- function(d) as.numeric(mi$Results[trimws(mi$Description) == d])
# ---- II. Methodology
add("II", "papers", 182, nrow(M))
add("II", "articles", 106, sum(M$DT == "ARTICLE")); add("II", "conference papers", 62, sum(M$DT == "CONFERENCE PAPER"))
add("II", "reviews", 11, sum(M$DT == "REVIEW")); add("II", "book chapters", 3, sum(M$DT == "BOOK CHAPTER"))
add("II", "cited references", 6680, g("References"))
miss <- function(f) r1(100 * mean(is.na(M[[f]]) | trimws(M[[f]]) == ""))
add("II", "DOI missing (%)", 4.4, miss("DI")); add("II", "Keywords Plus missing (%)", 11.0, miss("ID"))
add("II", "author keywords missing (%)", 15.9, miss("DE")); add("II", "corresponding author missing (%)", 20.9, miss("RP"))
add("II", "thesaurus rules", 14, length(SYN)); add("II", "stop words", 2, length(REM))
add("II", "authors (by name)", 781, g("Authors"))
add("II", "international co-authorship (%)", 23.6, r1(g("International co-authorships %")))
id <- table(unlist(lapply(strsplit(M$ID, ";"), function(v) unique(trimws(v)))))
add("II", "Keywords Plus 'HUMAN' papers", 75, id[["HUMAN"]]); add("II", "Keywords Plus 'ADULT' papers", 56, id[["ADULT"]])
nr <- sapply(strsplit(M$CR, ";"), length)
add("II", "median references, reviews", 61, median(nr[M$DT == "REVIEW"]))
add("II", "median references, articles", 37, median(nr[M$DT == "ARTICLE"]))
add("II", "median references, conference papers", 23, median(nr[M$DT == "CONFERENCE PAPER"]))
# ---- III.A overview and sources
add("III.A", "sources", 111, g("Sources (Journals, Books, etc)"))
add("III.A", "annual growth (%)", 15.8, r1(g("Annual Growth Rate %")))
add("III.A", "mean document age", 4.3, r1(g("Document Average Age")))
ac <- T("avgcit")
add("III.A", "papers 2016", 8, ac$n[ac$PY == 2016]); add("III.A", "papers 2025", 30, ac$n[ac$PY == 2025])
add("III.A", "papers since 2022", 106, sum(ac$n[ac$PY >= 2022]))
add("III.A", "share since 2022 (%)", 58, round(100 * sum(ac$n[ac$PY >= 2022]) / nrow(M)))
for (y in c(2016, 2020, 2021, 2025)) add("III.A", paste("mean citations", y), c(`2016` = 121, `2020` = 54, `2021` = 12, `2025` = 4)[[as.character(y)]], round(ac$TC[ac$PY == y]))
add("III.A", "max citations (Niu 2016)", 691, max(M$TC))
b <- T("bradford")
add("III.A", "Bradford zone 1 sources", 12, sum(b$Zone == "Zone 1")); add("III.A", "Bradford zone 2 sources", 39, sum(b$Zone == "Zone 2"))
add("III.A", "Bradford zone 3 sources", 60, sum(b$Zone == "Zone 3"))
add("III.A", "Bradford zone 1 papers", 63, sum(b$Freq[b$Zone == "Zone 1"]))
add("III.A", "Bradford zone 1 share (%)", 35, round(100 * sum(b$Freq[b$Zone == "Zone 1"]) / nrow(M)))
# ---- III.B authors
l <- T("lotka"); lf <- T("lotka_fit")
add("III.B", "authors with one paper", 677, l[[2]][l[[1]] == 1]); add("III.B", "share with one paper (%)", 86.7, r1(100 * l[[3]][l[[1]] == 1]))
add("III.B", "Lotka beta", 2.60, round(lf$beta, 2)); add("III.B", "Lotka R2", 0.94, round(lf$R2, 2))
lc <- T("local_citation_stats")
add("III.B", "local citations", 395, lc$local_citations); add("III.B", "papers cited locally", 81, lc$papers_cited_locally)
la <- T("local_cited_authors"); la$Author <- trimws(la$Author)
for (a in list(c("HEYMSFIELD SB", 60), c("TINSLEY GM", 52), c("GRAYBEAL AJ", 44), c("TREXLER ET", 42), c("HACKETT D", 31),
               c("MITCHELL L", 31), c("SCHOENFELD BJ", 30), c("SHEPHERD JA", 30)))
  add("III.B", paste("local citations", a[1]), a[2], la$LocalCitations[la$Author == a[1]])
# ---- III.C documents (Table IV) and RPYS
ld <- T("local_cited_docs")
tab4 <- list(c("MITCHELL L, 2018", 18, 52), c("MAJMUDAR MD, 2022", 17, 66), c("NIU Z, 2016", 16, 691), c("HEYMSFIELD SB, 2018", 16, 130),
             c("CHAPPELL AJ, 2018", 14, 71), c("MITCHELL L, 2017", 13, 59), c("CHEN S, 2017", 13, 235), c("SCHOENFELD BJ, 2020", 12, 44),
             c("PARDUE A, 2017", 12, 46), c("HALLIDAY TM, 2016", 12, 38), c("AFFUSO O, 2018", 10, 27), c("FARINA GL, 2016", 9, 33))
for (d in tab4) { i <- which(startsWith(ld$Paper, d[1]))[1]
  add("III.C", paste("LCS", d[1]), d[2], ld$LCS[i]); add("III.C", paste("GCS", d[1]), d[3], ld$GCS[i]) }
NetCC <- biblioNetwork(M, analysis = "co-citation", network = "references", sep = ";")
add("III.C", "distinct cited references", 6637, nrow(NetCC))
rt <- T("rpys_top_references"); fr <- function(p) rt$Freq[grepl(p, rt$Reference, fixed = TRUE)][1]
add("III.C", "Mitchell 2018 cited by", 15, fr("MITCHELL L SLATER G")); add("III.C", "Fagerberg 2018 cited by", 10, fr("FAGERBERG P"))
add("III.C", "Helms 2014 cited by", 10, fr("HELMS E R ARAGON A A FITSCHEN P J EVIDENCE")); add("III.C", "Hackett 2013 cited by", 9, fr("HACKETT D A JOHNSON N A"))
add("III.C", "VGG cited by", 9, fr("SIMONYAN K")); add("III.C", "ResNet cited by", 7, fr("HE K ZHANG X REN S SUN J"))
# ---- III.D trend topics (median years)
tt <- T("trend"); my <- function(k) tt$year_med[tt$item == toupper(k)]
for (k in list(c("resistance training", 2018), c("diet", 2019), c("nutrition", 2019), c("contest preparation", 2020), c("physique", 2020),
               c("fat loss", 2020), c("convolutional neural network", 2021), c("deep learning", 2022), c("learning to rank", 2022),
               c("computer vision", 2023), c("anthropometry", 2023), c("digital anthropometry", 2023), c("obesity", 2023),
               c("smartphone", 2024), c("body fat", 2024), c("siamese network", 2025)))
  add("III.D", paste("median year", k[1]), k[2], my(k[1]))
# ---- III.E conceptual structure
tm <- T("thematic_map"); ts <- T("thematic_map_stats")
add("III.E", "themes", 12, nrow(tm)); add("III.E", "modularity", 0.65, round(ts$modularity, 2))
add("III.E", "body composition occurrences", 140, tm$freq[tm$name == "body composition"])
add("III.E", "body composition keywords", 16, tm$n[tm$name == "body composition"])
add("III.E", "bodybuilding keywords", 12, tm$n[tm$name == "bodybuilding"])
q <- function(n) { x <- tm[tm$name == n, ]; paste0(ifelse(x$rcentrality > ts$origin_x, "C", "c"), ifelse(x$rdensity > ts$origin_y, "D", "d")) }
motor <- c("bodybuilding", "peak week", "silhouette"); basic <- c("body composition", "deep learning", "fat-free mass")
niche <- c("learning to rank", "siamese network", "2d image"); emerg <- c("resistance training", "3d reconstruction", "3d from single images")
add("III.E", "motor themes in quadrant", 3, sum(sapply(motor, q) == "CD")); add("III.E", "basic themes in quadrant", 3, sum(sapply(basic, q) == "Cd"))
add("III.E", "niche themes in quadrant", 3, sum(sapply(niche, q) == "cD")); add("III.E", "emerging themes in quadrant", 3, sum(sapply(emerg, q) == "cd"))
tf <- T("te_freq"); tn <- T("te_nodes"); te <- T("te_edges")
per <- table(cut(M$PY, c(2015, 2020, 2022, 2025)))
add("III.E", "papers 2016-2020", 58, per[[1]]); add("III.E", "papers 2021-2022", 40, per[[2]]); add("III.E", "papers 2023-2025", 84, per[[3]])
add("III.E", "body composition occurrences 2023-2025", 70, tf$freq[tf$period == 3 & tf$name == "body composition"])
inc <- function(a, sa, b, sb) te$Inclusion[te$from == tn$id[tn$name == a & tn$slice == sa] & te$to == tn$id[tn$name == b & tn$slice == sb]]
add("III.E", "inclusion neural networks -> body composition", 0.50, round(inc("neural networks", 1, "body composition", 2), 2))
add("III.E", "inclusion body composition P2 -> P3", 0.75, round(inc("body composition", 2, "body composition", 3), 2))
add("III.E", "inclusion bodybuilding P2 -> DXA P3", 0.50, round(inc("bodybuilding", 2, "dual-energy x-ray absorptiometry", 3), 2))
mt <- T("mca_terms"); me <- T("mca_eig")
add("III.E", "MCA terms", 30, nrow(mt)); add("III.E", "MCA cluster sizes 9/12/9", 9129, as.numeric(paste(table(mt$clust), collapse = "")))
add("III.E", "MCA dim 1 (%)", 42.0, r1(me$perc[1])); add("III.E", "MCA dim 2 (%)", 28.6, r1(me$perc[2]))
# ---- III.F intellectual structure
cn <- T("cocit_nodes"); ce <- T("cocit_edges"); cr <- T("cited_references_top")
add("III.F", "co-citation nodes (30 minus 1 isolate)", 29, nrow(cn)); add("III.F", "co-citation links", 290, nrow(ce))
add("III.F", "co-citation clusters", 2, length(unique(cn$cluster)))
add("III.F", "VGG rank by citations", 2, which(startsWith(cr$reference, "SIMONYAN K"))[1])
add("III.F", "ResNet rank by citations", 5, which(startsWith(cr$reference, "HE K"))[1])
add("III.F", "VGG/ResNet in co-citation network", 0, sum(grepl("^(simonyan|he k)", cn$name)))
cs <- T("cited_sources_top"); add("III.F", "TPAMI citations", 51, cs$citations[cs$source == "IEEE TRANS PATTERN ANAL MACH INTELL"])
hn <- T("hist_nodes"); he <- T("hist_edges"); cl <- setNames(hn$cluster, hn$name)
add("III.F", "historiograph papers (25 + 1)", 26, nrow(hn)); add("III.F", "historiograph links", 43, nrow(he))
add("III.F", "lineages", 4, length(unique(hn$cluster))); add("III.F", "links between lineages", 0, sum(cl[he$citing] != cl[he$cited]))
# ---- III.G social structure
st <- T("collab_stats")
add("III.G", "authors in largest component", 257, st$largest); add("III.G", "largest component (%)", 32.9, r1(100 * st$largest / st$authors))
add("III.G", "authors of the largest paper", 51, st$max_authors)
add("III.G", "largest component without it", 188, st$largest_without); add("III.G", "authors without it", 737, st$authors_without)
add("III.G", "collaboration groups", 7, length(unique(T("collab_nodes")$cluster)))
cc <- T("countries_scp_mcp"); cc$Country <- trimws(cc$Country)
add("III.G", "papers with corresponding-author country", 147, round(cc$Articles[1] / cc$Freq[1]))
add("III.G", "USA papers", 48, cc$Articles[cc$Country == "USA"]); add("III.G", "USA single-country", 40, cc$SCP[cc$Country == "USA"])
add("III.G", "Korea papers (all SCP)", 12, cc$SCP[cc$Country == "KOREA"]); add("III.G", "Japan papers (all SCP)", 4, cc$SCP[cc$Country == "JAPAN"])
kl <- T("country_links"); lk <- function(a, b) kl$weight[(kl$from == a & kl$to == b) | (kl$from == b & kl$to == a)]
add("III.G", "USA-China", 6, lk("USA", "CHINA")); add("III.G", "USA-Italy", 5, lk("USA", "ITALY"))
add("III.G", "USA-UK", 4, lk("USA", "UNITED KINGDOM")); add("III.G", "USA-Spain", 4, lk("USA", "SPAIN"))
add("III.G", "USA-New Zealand", 4, lk("USA", "NEW ZEALAND")); add("III.G", "UK-New Zealand", 3, lk("UNITED KINGDOM", "NEW ZEALAND"))
add("III.G", "Italy-Spain", 3, lk("ITALY", "SPAIN"))
ks <- T("country_stats"); add("III.G", "countries", 49, ks$countries); add("III.G", "countries with a link", 32, ks$with_international_links)
# ---- III.H coupling
cp <- T("coupling_stats")
add("III.H", "coupled papers shown", 49, cp$nodes); add("III.H", "coupling fronts", 8, cp$clusters)
add("III.H", "coupling modularity", 0.61, round(cp$modularity, 2))
# ---- IV/V limitations
deM <- is.na(M$DE) | trimws(M$DE) == ""
add("V", "papers without author keywords", 29, sum(deM))
add("V", "conference papers without author keywords", 13, sum(deM & M$DT == "CONFERENCE PAPER"))

res <- do.call(rbind, chk)
out(res, "paper_numbers")
cat(sprintf("%d numbers checked, %d differ\n", nrow(res), sum(!res$ok)))
if (any(!res$ok)) { print(res[!res$ok, ], row.names = FALSE); stop("numbers in the paper differ from the data") }
