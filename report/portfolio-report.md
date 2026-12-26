# Modelling Global Life Expectancy from Health and Socioeconomic Factors

**Vika Permata Joe and Kit Mak — STAC67 Regression Analysis, University of Toronto Scarborough, Fall 2025**

*Portfolio companion to the original submitted report dated 2 December 2025. The original results have been independently verified from the supplied data. This companion provides a concise retrospective interpretation with explicit methodological limitations.*

[Original course report (PDF)](life-expectancy-report.pdf) · [Original R Markdown source](../scripts/life-expectancy-regression.Rmd)

## Abstract

This joint project investigates relationships between global life expectancy and health and socioeconomic indicators in country-year data from 2000–2015. The workflow included exploratory analysis, missing-data and inclusion decisions, multicollinearity screening, log transformations, and comparison of main-effects, interaction, and polynomial-interaction regression models. Following the original filtering rules, 1,107 country-year observations across 105 countries were retained from 2,938 original rows. The final polynomial-interaction model achieved R² = 0.9227 and adjusted R² = 0.9218, with the lowest AIC, BIC and PRESS among the three candidate specifications. Associations involving income composition, adult mortality and other health indicators illustrate the potential of regression for analysing population-level variation, while the sampling structure, missingness and diagnostic limitations constrain generalization and causal interpretation.

## 1. Research question and motivation

To what extent are health, demographic and socioeconomic indicators associated with differences in life expectancy across countries, and which candidate regression specification best captures these relationships?

The project addresses a challenge common to applied statistics: predictors such as income-related measures, mortality and vaccination indicators can be strongly correlated, and their relationships with life expectancy may be nonlinear. A model with many predictors is not necessarily more informative; model selection, diagnostics and interpretability are central to the analysis.

## 2. Data and preparation

The original course report identifies the supplied data as WHO life expectancy data. The CSV contains 2,938 observations, 22 variables and 193 distinct country names, covering 2000–2015.

| Dataset stage | Observations | Distinct country names |
|---|---:|---:|
| Original | 2,938 | 193 |
| After original filters | 1,107 | 105 |

The response was life expectancy in years. The original code excluded observations with missing alcohol, childhood thinness, GDP, total expenditure, population or hepatitis B values, then retained records where schooling was positive, population exceeded 100,000, under-five deaths were positive, and income composition was greater than zero and no more than one. BMI was omitted from the model.

The report describes broader concerns about implausible values and missingness. The exact filtering conditions above are taken from the executable source and reproduce the original analysis counts. The loss of approximately 62.3% of the original records is a material limitation.

The original workflow also reviewed predictors' correlations and VIF values, progressively removing redundant predictors (including infant deaths, GDP, one childhood thinness measure, schooling, hepatitis B and polio). Some highly skewed predictors were transformed using log(1 + x): under-five deaths, percentage expenditure, population and HIV/AIDS.

## 3. Model development

### Main-effects specification

The initial linear specification included retained predictors and development status. Backward elimination with AIC removed measles, retaining 11 predictor terms. Residual diagnostics motivated further examination of nonlinearity and interactions.

### Interaction specification

The next specification examined interactions involving alcohol and childhood thinness, adult mortality and log(HIV/AIDS), and log(under-five deaths) and income composition. Backward AIC selection retained the first two interactions and 12 predictor terms in total.

### Polynomial-interaction specification

The final model incorporated a quadratic term for adult mortality alongside the two retained interaction terms. Its 13 predictor terms were:

- Alcohol, childhood thinness (ages 5–9 as labelled in the data), adult mortality and adult mortality squared;
- log(under-five deaths + 1), total expenditure, diphtheria, income composition, log(percentage expenditure + 1), log(population + 1), and log(HIV/AIDS + 1);
- alcohol × childhood thinness, and adult mortality × log(HIV/AIDS + 1).

It was estimated by ordinary least squares on the original untransformed life-expectancy outcome. The supplied submitted project uses log-transformed predictors, but **does not fit a Box–Cox response transformation, weighted least squares or robust standard errors**.

## 4. Model comparison

All three fitted models use 1,107 observations.

| Metric | Main effects | Interaction | Polynomial + interaction |
|---|---:|---:|---:|
| Predictor terms (excluding intercept) | 11 | 12 | 13 |
| R² | 0.895198 | 0.899370 | **0.922737** |
| Adjusted R² | 0.894146 | 0.898266 | **0.921818** |
| In-sample MSE (years²) | 8.983529 | 8.625933 | **6.622935** |
| AIC | 5597.830 | 5554.864 | **5264.356** |
| BIC | 5662.952 | 5624.995 | **5339.497** |
| PRESS | 10184.541 | 9805.151 | **7550.819** |
| PRESS / n (years²) | 9.200127 | 8.857408 | **6.820974** |

![Verified regression model comparison](../assets/figures/model-comparison.png)

The final model improved both fit and the fixed-specification leave-one-row-out prediction criterion. The corresponding root mean PRESS error is approximately 2.61 years. The final residual variance estimate, using residual degrees of freedom, is 6.707767 years².

The original report also presents Mallows' Cp, but the original function uses each fitted model's own RSS/n as its variance benchmark. Therefore the Cp calculation always reduces to twice the number of estimated coefficients and is not a valid independent Cp comparison. It is retained in the original source for transparency, but not used as evidence for selection here. AIC, BIC, adjusted R² and PRESS all favour the polynomial-interaction model regardless.

## 5. Diagnostic analysis and interpretation

![Original model residual, Q–Q, scale-location and leverage plots](../assets/figures/original-final-diagnostics.png)

The original residual plots were used to assess linearity, independence, normality and equal variance. The polynomial model reduced curvature in the residual pattern relative to the main-effects model. The Q–Q plot nevertheless shows tail departures and the scale-location plot implies residual spread is not perfectly uniform. Country-year observations are also repeated within countries, so independence is not automatically satisfied.

The original report finds a positive association between income composition and life expectancy, with an observed difference of 19.89 years between the reported upper and lower income-composition quartile groups. This is an unadjusted descriptive difference in the filtered observations, not a causal effect.

Adult mortality enters quadratically and interacts with log(HIV/AIDS + 1). Consequently the association of mortality with life expectancy varies with both mortality level and the HIV/AIDS measure. Similarly, the association of the log-transformed HIV/AIDS variable is conditional on adult mortality. A single unconditional percentage-effect interpretation is not appropriate.

## 6. Limitations and extensions

- **Missingness and selection:** excluding rows with missing variables or small populations reduces the data substantially and may produce selection bias. Missingness mechanisms were not formally established.
- **Country-year structure:** multiple records per country may violate independence. Country-level clustered analysis, hierarchical models or panel methods could be investigated.
- **Predictive evaluation:** PRESS uses leave-one-row-out predictions for the selected specification. Rows from the same country can remain in training. Selection used the same data, so this is not an independent estimate of performance on new countries or years. Country-grouped or chronological validation would be more informative.
- **Model interpretation:** associations depend on predictor scale, nonlinear terms and interactions. The dataset is observational; causal claims require additional assumptions and study design.
- **Original report figures:** the archived exploratory image referenced as BMI in the source appears labelled GDP in the submitted report. This historical inconsistency is preserved rather than silently replacing the original graphic. Use the data/code rather than that figure to interpret BMI.
- **Source verification:** the original dataset's exact distribution terms have not been verified. The CSV is therefore not tracked by Git in this portfolio package.

## 7. Collaboration and contributions

The original report credits Vika Permata Joe for shared data cleaning, the main regression modelling process, LINE assumption checks, backward elimination, construction of interaction and polynomial terms, model selection, final validation and diagnostics, and joint report/presentation writing. Kit Mak is credited with shared data cleaning, EDA, multicollinearity checks, main findings, limitations and future directions, as well as joint report/presentation writing.

## 8. Conclusion

Careful model development substantially improved fit and leave-one-row-out prediction error compared with a main-effects baseline. More importantly, the project demonstrates how regression diagnostics, nonlinear relationships and model comparison can be used to investigate an applied population-health question without conflating fit with causality or independent predictive performance.

The original report and its references remain available [here](life-expectancy-report.pdf). Student IDs have been removed; the report's original wording and results are otherwise preserved.
