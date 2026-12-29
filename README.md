# Evaluating credit default prediction models

Which information is worth collecting to assess repayment risk in Sri Lankan buy now, pay later (BNPL) services? This final-year research project compares credit models and feature sets, then uses evidence from four existing datasets and a proposed Sri Lankan survey to design a local BNPL dataset.

**Project status** — Research design and exploratory analysis. The [Home Credit notebook](EDA/Home_Credit.ipynb) is an initial scaffold. The model comparisons, survey and interactive dashboard are planned.

## Research question

How do credit-risk models and feature sets compare in predicting repayment difficulty, and which attributes should a Sri Lankan BNPL provider collect to evaluate that risk locally?

## Four datasets and a Sri Lankan survey

Each dataset answers a different question. The analyses use separate populations. Their findings guide the survey and the choice of fields for the proposed dataset.

| Dataset | What the project investigates |
| --- | --- |
| **Home Credit** | Which application and repayment history features predict payment difficulty? Does recent repayment behaviour add information beyond earlier history? |
| **FraudNLP** | Which transaction and session patterns distinguish confirmed fraud from ordinary banking activity? Which behavioural indicators could be useful to collect for BNPL research? |
| **Olist** | How do purchase value, frequency and instalment choices vary across merchants and product categories? How stable are customer segments based on recency, frequency and monetary value? |
| **Indonesian E-Paylater survey** | How are promotions, social influence, self-control and impulsive buying associated with BNPL use? Which questions could help investigate these relationships in Sri Lanka? |

After ethics approval, the **Sri Lankan survey** will pilot questions with consenting adults about BNPL use, purchases, experiences and reported repayment difficulties. Where the sample and measurements support it, the analysis will examine associations with reported difficulties. The survey will help assess local relevance and practicality. Evaluating local prediction accuracy requires verified repayment records.

## Credit model evaluation

Home Credit provides the primary evidence for comparing Logistic Regression, Random Forest and XGBoost. Its `TARGET` represents payment difficulty as defined by the source. Each model will use the same applicant splits across three feature sets.

- **Application only** — Affordability, debt and other information available at application.
- **Application and history** — Previous accounts, credit utilisation, late payments, payment completeness and changes between earlier and recent repayment behaviour.
- **Selected features** — A subset chosen within development folds to assess how much predictive information it retains.

| Dimension | Planned assessment |
| --- | --- |
| Predictive performance | Compare ROC-AUC and average precision. Report precision, recall and confusion matrices at documented thresholds. |
| Explainability | Examine logistic coefficients, SHAP values, grouped permutation importance and feature removal. Check whether explanations agree across runs. |
| Calibration | Compare predicted probabilities with observed rates using reliability plots, Brier score and log loss. Test sigmoid or isotonic calibration where justified. |
| Robustness | Repeat validation and assess sensitivity to missing data, repayment history coverage and demographic group membership where sample sizes permit. |

Preprocessing, feature selection, resampling, tuning and calibration will use development folds only. The final evaluation will use an untouched test set with separate applicants. Features will use information available before the lending decision.

## Interactive dashboard

The planned Streamlit dashboard will connect two views.

### Attribute selection and dataset design

Compare model results across feature sets and explore the evidence behind each candidate field. The attribute dictionary will show how each field is defined, which datasets and survey findings support it, when it becomes available and how practical it is to collect. The proposed schema will link customers, merchants, orders, credit exposure and repayments, with distinct outcomes for fraud and payment difficulty.

### Customer-level demonstration

Select a held-out Home Credit applicant, model and feature set. Explore the estimated probability of payment difficulty and use SHAP explanations to see which attributes raised or lowered the estimate. Compare the same applicant with and without repayment history, then check whether the difference holds across the test population.

The demonstration uses Home Credit examples for research. The prototype will not make live lending decisions.

## Planned outputs

- Reproducible model comparisons, explanation and calibration plots, and robustness findings.
- A Sri Lankan survey pilot dataset, attribute dictionary and proposed BNPL data schema.
- An interactive Streamlit dashboard and research report.
