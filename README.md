# What Shapes Global Life Expectancy?

**Modelling global life expectancy from health and socioeconomic factors using multiple linear regression**

Vika Permata Joe & Kit Mak · University of Toronto Scarborough · STAC67 Regression Analysis · Fall 2025

Why do people in some countries live longer than others? This collaborative project investigates the statistical associations between life expectancy, health indicators, and socioeconomic conditions using country-year observations from 2000–2015. We compared multiple linear regression specifications, examined multicollinearity and model assumptions, and selected a polynomial-interaction model informed by diagnostic evidence.

[Read the technical portfolio report](report/portfolio-report.md) · [View the original final report (PDF)](report/life-expectancy-report.pdf) · [Explore the original R Markdown analysis](scripts/life-expectancy-regression.Rmd)

## Project at a glance

| Dataset | Final model |
|---|---|
| 2,938 raw country-year observations | 13 predictor terms |
| 193 distinct country names, 2000–2015 | R² = **0.9227** |
| 1,107 rows across 105 countries after documented filtering | Adjusted R² = **0.9218** |
| 22 raw variables | Leave-one-row-out PRESS/n = **6.821 years²** |

R² measures fit to the analysed observations, not causal explanation or performance on unseen countries.

## Statistical approach

1. Audited missingness, distributions and implausible values; applied the original inclusion rules.
2. Examined correlations and used variance inflation factors (VIF) to reduce multicollinearity.
3. Transformed skewed predictors with log(1 + x) and built a main-effects multiple linear regression.
4. Compared interactions and nonlinear structure, using backward AIC selection.
5. Evaluated model fit, PRESS and residual, Q–Q, scale-location and leverage diagnostics.

## Results

![Model fit and leave-one-row-out error comparison](assets/figures/model-comparison.png)

| Model | Adjusted R² | AIC | PRESS / n (years²) |
|---|---:|---:|---:|
| Main effects | 0.8941 | 5597.83 | 9.200 |
| Interaction | 0.8983 | 5554.86 | 8.857 |
| **Polynomial + interaction** | **0.9218** | **5264.36** | **6.821** |

The final polynomial-interaction model includes a quadratic term in adult mortality and interactions between alcohol and childhood thinness, and adult mortality and log-transformed HIV/AIDS. It had the highest adjusted R² and lowest AIC, BIC and PRESS among the three compared specifications. The original results were independently verified from the supplied dataset for this portfolio.

The model identified associations involving income composition, adult mortality and other health indicators. The nonlinear and interaction terms mean that the associations of individual predictors depend on other variables or the predictor's level. They should not be interpreted as causal effects.

![The original final model diagnostic panels](assets/figures/original-final-diagnostics.png)

The diagnostics improved after model refinement, but remaining departures from normality and constant residual variance, complete-case selection and repeated observations within countries limit inference. PRESS is leave-one-row-out error for the chosen model, not validation of the entire modelling procedure on unseen countries or future years.

## My contribution — Vika Permata Joe

- Shared data cleaning and preparation.
- Led the main regression modelling workflow: checking LINE assumptions, backward elimination, interaction and polynomial terms, and model selection.
- Conducted final model validation and diagnostic analysis.
- Co-wrote the report and presentation.

Kit Mak contributed data cleaning, exploratory data analysis, VIF screening, interpretation of main findings, limitations, and report and presentation preparation. Contributions are based on the original joint report.

## Tools

R · R Markdown · tidyverse · ggplot2 · car · ordinary least squares · VIF · AIC/BIC · PRESS · residual diagnostics

## Repository guide

| Location | What's included |
|---|---|
| [scripts/](scripts/) | Original R Markdown (portable paths, student IDs removed), independent verification and portfolio plotting helpers |
| [report/](report/) | Original course report (student IDs redacted) and concise technical portfolio report |
| [results/](results/) | Verified aggregate model performance and dataset counts |
| [assets/](assets/) | Original archived report graphics and a new comparison chart |
| [private-data/](private-data/) | Instructions for authorized local data access |

The original CSV is included only in the local preparation archive and ignored by Git until its source and redistribution terms are confirmed. See [reproduction instructions](scripts/README.md). The full R Markdown knit has not been rerun in the packaging environment; the independent numerical audit was run successfully.

Academic group project. Obtain any necessary course/co-author permissions before making the repository public.
