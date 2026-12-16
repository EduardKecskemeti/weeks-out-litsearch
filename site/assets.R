# Quarto pre-render: copy the figures, the PRISMA diagram and the paper into site/assets.
dir.create("assets", showWarnings = FALSE)
figs <- list.files("../mapping/figures", pattern = "\\.svg$", full.names = TRUE)
file.copy(figs, "assets", overwrite = TRUE)
file.copy(c("../results/mapping/prisma_flow.svg",
            "../paper/science-mapping/Kecskemeti_Science_Mapping_Bibliometrix.pdf",
            "../mapping/reference/eids_final_182.txt",
            "../paper/graphical-abstract/graphical_abstract.png",
            "../paper/graphical-abstract/graphical_abstract.pdf"), "assets", overwrite = TRUE)
