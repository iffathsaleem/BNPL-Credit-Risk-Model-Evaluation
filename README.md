# Evaluating credit default prediction models

This final-year research project compares how well credit models identify repayment difficulty, how clearly they explain predictions, how closely predicted probabilities match observed outcomes and how stable the results are. The findings will guide the design of a dataset for buy now, pay later (BNPL) services in Sri Lanka.

**Status** — Research design and exploratory analysis. The [Home Credit notebook](EDA/Home_Credit.ipynb) is an initial scaffold. The comparisons and survey below are planned.

## Research question

How do Logistic Regression, Random Forest and XGBoost compare across predictive performance, explainability, calibration and robustness? Which attributes should a Sri Lankan BNPL provider collect to evaluate repayment risk locally?

## Model evaluation

Home Credit is the primary dataset. Its `TARGET` records payment difficulty as defined by the source. Each model will use the same applicant splits across three feature sets.

- **Application only** — Affordability, debt and other information available at application.
- **Application and history** — Previous accounts, credit utilisation, late payments, payment completeness and changes between earlier and recent repayment behaviour.
- **Selected features** — A smaller set chosen within the development folds to test how much predictive information it retains.

| Dimension | Planned assessment |
| --- | --- |
| Predictive performance | Compare ROC-AUC and average precision. Report precision, recall and confusion matrices at documented thresholds. |
| Explainability | Examine logistic coefficients, SHAP values, grouped permutation importance and feature removal. Check whether explanations agree across runs. |
| Calibration | Compare predicted probabilities with observed rates using reliability plots, Brier score and log loss. Test sigmoid or isotonic calibration where justified. |
| Robustness | Repeat validation and assess sensitivity to missing data, repayment history coverage and demographic group membership where sample sizes permit. |

Preprocessing, feature selection, resampling, tuning and calibration will use development folds only. The final evaluation will use an untouched test set with separate applicants. Features will use information available before the lending decision.

## Sri Lankan BNPL data requirements

The project lacks linked Sri Lankan records covering credit, purchases and verified repayments for the same customers. Each supporting source will be analysed separately.

| Source | Role |
| --- | --- |
| FraudNLP | Identify behavioural indicators that may inform future data collection. Fraud events and repayment outcomes have distinct labels. |
| Olist | Explore spending, merchant and instalment patterns. Check the stability of customer segments based on recency, frequency and monetary value. |
| Indonesian E-Paylater survey | Examine associations with BNPL use and inform questionnaire design. |
| Proposed Sri Lankan survey | Pilot questions about usage, experiences and reported payment difficulties with consenting adults after ethics approval. |

The survey will help assess local relevance. Measuring predictive accuracy in Sri Lanka requires verified local repayment outcomes.

## Planned outputs

- A reproducible model comparison with explanations, calibration plots and robustness findings.
- An attribute dictionary and proposed schema linking customers, merchants, orders, exposure and repayment outcomes.
- A survey pilot dataset, dashboard and research report.\n