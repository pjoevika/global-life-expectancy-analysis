# Analysis source

- [life-expectancy-regression.Rmd](life-expectancy-regression.Rmd): original collaborative STAC67 R Markdown document, with portable data and graphics paths, original report date and student IDs redacted. All statistical code and original report discussion are preserved. The 23 images referenced in the document were restored from the PDF, so no separately stored screenshots are required.
- [verify_model_results.py](verify_model_results.py): new portfolio audit helper, an independent NumPy/Pandas implementation of the comparison models and backward AIC. It is **not** original submitted coursework.
- [plot_public_results.py](plot_public_results.py): new portfolio chart script using the verified aggregate table only.

## Reproduce locally

The original analysis uses R, R Markdown, knitr and the packages listed at the top of the source: tidyverse, MASS, ggplot2, onewaytests, readxl, leaps, corrplot, MPV, olsrr, ggpubr, mice, Amelia, car, dplyr and lmtest. PDF rendering also requires a working XeLaTeX installation.

1. Restore the authorized dataset at `private-data/Life Expectancy Data.csv` (see [data notes](../private-data/README.md)).
2. Open the Rmd in RStudio and run the chunks or knit the document; the file uses paths relative to the `scripts/` directory.
3. Alternatively, from the repository root, run `Rscript -e 'rmarkdown::render("scripts/life-expectancy-regression.Rmd")'`.

R was unavailable in the portfolio packaging environment, so a full R Markdown knit has not been tested. The independent Python verification was run successfully with the original CSV and matched all reported model-comparison metrics.

With Python 3, NumPy and Pandas, run `python scripts/verify_model_results.py`. To recreate the portfolio comparison chart, install Matplotlib and run `python scripts/plot_public_results.py`. Neither script modifies the original data or archived results.

The archived report's Mallows' Cp implementation and some interpretations have limitations; read [the portfolio report](../report/portfolio-report.md) for the distinction between the original submission and subsequent methodological review.
