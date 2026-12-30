# Home Credit Default Risk

**Does repayment history add useful information at application time?**

[PDF report](../Home_Credit.pdf) · [Data access and checksums](../../../data/raw/Home_Credit/) · [Original source](https://www.kaggle.com/competitions/home-credit-default-risk/data) · [Notebook](../../Home_Credit.ipynb)

**307,511 labelled applications** · **24,825 cases of payment difficulty** · **50.23% with both history windows**

The positive outcome occurred in 8.07% of applications. A model that always predicted the majority class would reach 91.93% accuracy while missing every positive case.

Among applicants with at least three instalments in each window, payment difficulty occurred in 13.40% of cases with worsening repayment and 7.31% of cases with little change.

The source defines payment difficulty using undisclosed thresholds. These comparisons describe associations, and a separate model evaluation is needed to measure predictive improvement.

## Figures and findings

### 1. Application coverage

The labelled file has 122 columns. The unlabelled file contains 48,744 applications. Missingness for EXT_SOURCE_1 differs by 14.26 percentage points between the two files.

![Application coverage](figure-01.png)

### 2. Linking prior records

Instalment records cover 94.84% of applicants across all available dates. Credit card balances cover 28.26%. Aggregate records by applicant before joining them.

![Linking prior records](figure-02.png)

### 3. Income, credit and age

Median annual income is 147,150 in source units. Median credit is 513,531. The log scale displays the long right tails without discarding high values.

![Income, credit and age](figure-03.png)

### 4. Related application measures

Credit and goods prices measure closely related amounts. Check whether retaining both adds information before interpreting their separate contributions.

![Related application measures](figure-04.png)

### 5. Risk across application bands

The observed rate falls from 15.21% to 3.59% between the lowest and highest EXT_SOURCE_2 groups. The bands describe the sample and include uncertainty intervals.

![Risk across application bands](figure-05.png)

### 6. Differences across applicant groups

Cash loans show 8.35% payment difficulty and revolving loans 5.48%. Smaller categories have wider intervals. These comparisons cannot justify demographic lending rules.

![Differences across applicant groups](figure-06.png)

### 7. Missing data and outcomes

Applicants missing bureau enquiry counts had an outcome rate about 2.62 percentage points higher. The six enquiry fields share the same missingness pattern.

![Missing data and outcomes](figure-07.png)

### 8. External score availability

The three digits indicate which external scores are available. All three are present for 35.64% of labelled applications and 48.38% of unlabelled applications.

![External score availability](figure-08.png)

### 9. Prior borrowing and refusals

The outcome rate was 12.30% when more than a quarter of prior applications were refused, compared with 7.28% for a refusal share up to one quarter.

![Prior borrowing and refusals](figure-09.png)

### 10. Bureau status by month

These counts represent account-months. C denotes a closed credit and X indicates an unknown status. Earlier monthly records exclude the application month.

![Bureau status by month](figure-10.png)

### 11. Monthly account histories

Card utilisation uses positive credit limits. The overdue share counts months with positive days past due. Both depend on how much history is available.

![Monthly account histories](figure-11.png)

### 12. Payment completeness

Of 296 applicants with at most 90% of scheduled amounts paid, 29.39% experienced difficulty. The rate was 8.06% among 215,457 with complete payments.

![Payment completeness](figure-12.png)

### 13. Recent versus earlier repayments

Compare the last 90 days with the preceding 275 days. A change above ten percentage points indicates more frequent late payments. The stricter comparison requires three instalments per window.

![Recent versus earlier repayments](figure-13.png)

### 14. Repayment measures together

The rank correlations show how the applicant-level measures vary together. A weak overall association can conceal differences between groups with different history coverage.

![Repayment measures together](figure-14.png)

### 15. Sensitivity to the change threshold

At a ten-point threshold, applicants with no late payments had a 6.55% outcome rate. Those with similar rates across periods but some late payments had an 11.39% rate.

![Sensitivity to the change threshold](figure-15.png)

### 16. Credit exposure and late payments

Each cell compares the observed outcome within a credit-to-income band and a historical late-payment group. The count panel shows which estimates rely on fewer applicants.

![Credit exposure and late payments](figure-16.png)

### 17. Repayment within external score bands

Across 217,121 applicants with both measures, the gap between more than 25% late and no late payments ranged from 3.74 to 10.39 percentage points across score groups.

![Repayment within external score bands](figure-17.png)
