# Step 8: PRISMA 2020 flow diagram of the record selection (from mapping/reference/prisma_counts.tsv).
# Drawn with DiagrammeR in the layout of the PRISMA 2020 flow diagram for new reviews
# (Page et al., BMJ 2021;372:n71). The PRISMA2020 R package needs CRAN-only dependencies,
# so the same boxes are drawn here directly.
suppressPackageStartupMessages({ library(DiagrammeR); library(DiagrammeRsvg); library(rsvg) })
dir.create("results/mapping", recursive = TRUE, showWarnings = FALSE)
p <- read.delim("mapping/reference/prisma_counts.tsv", stringsAsFactors = FALSE)
n <- function(stage) p$n[p$stage == stage]
fmt <- function(x) formatC(x, big.mark = ",", format = "d")
lines <- function(stage) paste0(p$box[p$stage == stage], " (n = ", fmt(p$n[p$stage == stage]), ")", collapse = "\\l")

ident  <- sum(n("identification")[1:5])
stopifnot(ident == n("identification")[6])
ex1    <- sum(n("excluded_stage1"))
stopifnot(n("screening") - ex1 == n("eligibility"), n("eligibility") - n("excluded_stage2") == n("included"))

dot <- sprintf('
digraph prisma {
  graph [rankdir = TB, splines = ortho, nodesep = 0.5, ranksep = 0.35, fontname = "Helvetica"]
  node  [shape = box, style = "rounded,filled", fillcolor = "white", color = "#7F7F7F", fontname = "Helvetica", fontsize = 10, width = 3.6]
  edge  [color = "#7F7F7F", arrowsize = 0.6]
  id   [label = "Records identified from Scopus\\n(5 TITLE-ABS queries, 7 and 9 Nov 2026)\\n(n = %s)\\l%s\\l", fillcolor = "#E8F1F8"]
  dup  [label = "Records removed before screening:\\lduplicates between blocks (n = %s)\\l"]
  scr  [label = "Records screened, stage 1\\n(title and abstract)\\n(n = %s)"]
  ex1  [label = "Records excluded, stage 1 (n = %s)\\l%s\\l", fontsize = 9]
  elg  [label = "Records assessed for core relevance, stage 2\\n(two reviewers, ASReview)\\n(n = %s)"]
  ex2  [label = "Records excluded, stage 2:\\lE12 not core-relevant (n = %s)\\l"]
  inc  [label = "Studies included in the\\nbibliometric analysis\\n(n = %s)", fillcolor = "#E6F4EF"]
  {rank = same; id; dup}  {rank = same; scr; ex1}  {rank = same; elg; ex2}
  id -> scr -> elg -> inc
  id -> dup  scr -> ex1  elg -> ex2
}', fmt(ident), lines("identification")[1], fmt(n("removed")), fmt(n("screening")), fmt(ex1),
   lines("excluded_stage1"), fmt(n("eligibility")), fmt(n("excluded_stage2")), fmt(n("included")))
# the five block lines go into the identification box
dot <- sub(lines("identification")[1], paste0(p$box[p$stage == "identification"][1:5], ": ",
            fmt(n("identification")[1:5]), collapse = "\\l"), dot, fixed = TRUE)
writeLines(dot, "results/mapping/prisma_flow.dot")
svg <- export_svg(grViz(dot))
writeLines(svg, "results/mapping/prisma_flow.svg")
rsvg_png(charToRaw(svg), "results/mapping/prisma_flow.png", width = 1400)
cat("06_prisma done\n")
