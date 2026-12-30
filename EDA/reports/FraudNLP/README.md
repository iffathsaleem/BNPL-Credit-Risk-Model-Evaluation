# FraudNLP banking activity

**Do transaction amounts and session patterns differ in confirmed cases?**

[PDF report](../FraudNLP.pdf) · [Data access and checksums](../../../data/raw/FraudNLP/) · [Original source](https://github.com/pboulieris/FraudNLP) · [Notebook](../../FraudNLP.ipynb)

**105,303 transactions** · **101 confirmed cases** · **95 cases with comparable amounts**

Fraud accounts for 0.096% of the file. The median transaction amount was 6,110 in confirmed cases and 100 in other transactions, in the source units.

Confirmed cases had a median of 98 action groups compared with 34 for other transactions. After matching on amount, the median difference was 64 actions.

The file lacks a stable customer key and a shared calendar timeline. Session patterns can inform future data collection, but a fraud label cannot validate repayment risk.

## Figures and findings

### 1. Class balance and field coverage

The logarithmic axis makes the 101 confirmed cases visible alongside 105,202 other transactions. All six numerical measurements are populated.

![Class balance and field coverage](figure-01.png)

### 2. Session distributions

The cumulative curves show how amounts, execution times and sequence lengths differ. Action and timing counts agree for 99.98% of transactions.

![Session distributions](figure-02.png)

### 3. Starting actions and transaction value

The file contains 125 distinct starting codes. The scatter plot shows how session length varies with amount. The codes are anonymised and should not be assigned unsupported meanings.

![Starting actions and transaction value](figure-03.png)

### 4. Timing structure

Every timing list begins with zero. At least one decrease occurs in 99.37% of sessions, which rules out interpreting the values as a cumulative clock.

![Timing structure](figure-04.png)

### 5. Case rates by measurement

The lowest beneficiary-frequency band contains 63 of 101 cases. Its case rate is 0.298% across 21,109 transactions. The reference line marks the overall rate.

![Case rates by measurement](figure-05.png)

### 6. Relationships between measurements

Action counts and timing counts have nearly identical ranks. Keeping both as independent features would largely duplicate the same information.

![Relationships between measurements](figure-06.png)

### 7. Differences between classes

Amount has the largest rank difference at 0.967. Beneficiary frequency is lower for confirmed cases. The reference period for these frequencies requires verification.

![Differences between classes](figure-07.png)

### 8. Amount and activity together

The upper amount band contains 98 of the 101 cases. Within that band, median action counts were 97.5 for confirmed cases and 38 for other transactions.

![Amount and activity together](figure-08.png)

### 9. Matching on amount

Each case needed at least 20 other transactions within 10% of its amount. Among the 95 eligible cases, 70.5% exceeded the comparison median for action count. Windows can overlap.

![Matching on amount](figure-09.png)
