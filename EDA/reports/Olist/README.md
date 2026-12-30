# Olist Brazilian E-Commerce

**How do purchase value, instalment choices and repeat buying vary?**

[PDF report](../Olist.pdf) · [Raw CSV files](../../../data/raw/Olist/) · [Original source](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) · [Notebook](../../Olist.ipynb)

**99,441 orders** · **96,478 delivered orders** · **93,358 distinct buyers**

Multiple instalments appeared in 32.5% of delivered baskets worth up to R$50 and 76.2% of baskets above R$1,000 with a payment record.

Only 2,801 customers purchased more than once. The strongest two-cluster solution separated repeat buyers from one-time buyers exactly.

The nine tables cover orders, customers, items, payments, products, sellers, reviews, locations and translations. Instalment choices describe checkout arrangements. Repayment outcomes are unavailable.

## Figures and findings

### 1. Why the join order matters

Joining items, payments and reviews directly would expand 99,441 orders to 119,143 rows. Aggregate each table before comparing order totals.

![Why the join order matters](figure-01.png)

### 2. Delivered orders and spending

Median merchandise value was R$86.58 and the mean was R$137.04. One delivered order lacked a payment record. A further 299 differed from merchandise plus freight by more than one cent.

![Delivered orders and spending](figure-02.png)

### 3. Purchasing and payment choices

Monthly totals use the purchase date of delivered orders. The first and last months are incomplete. An order with several payment records uses the maximum instalment count.

![Purchasing and payment choices](figure-03.png)

### 4. Instalments by basket value

Multiple instalments become more common as merchandise value rises. The comparison excludes freight and uses orders with known payment information.

![Instalments by basket value](figure-04.png)

### 5. Category and seller concentration

Health and beauty accounts for 9.33% of delivered merchandise value. The largest tenth of sellers account for 67.1%. Each seller receives only the value of its own items.

![Category and seller concentration](figure-05.png)

### 6. Single-category credit card orders

Restricting the sample to one category and one card payment avoids assigning one plan to multiple categories. Median basket size and instalment share have a rank correlation of 0.73.

![Single-category credit card orders](figure-06.png)

### 7. Comparing categories at similar prices

With a common price mix, the multiple-instalment share fell from 83.9% to 79.8% for watches and gifts and rose from 54.5% to 55.9% for computers and accessories.

![Comparing categories at similar prices](figure-07.png)

### 8. Delivery and reviews

The average score was 4.31 for orders at least seven days early and 1.70 for orders more than seven days late. Multiple reviews were averaged within each order.

![Delivery and reviews](figure-08.png)

### 9. Customer purchase histories

Recency measures days since the last order. Frequency counts orders and monetary value sums merchandise. The median customer had one order worth R$89.73.

![Customer purchase histories](figure-09.png)

### 10. Relationships between spending measures

Frequency and total value have a rank correlation of 0.15. Most customers have a single order, which limits the information available from frequency.

![Relationships between spending measures](figure-10.png)

### 11. Repeat buying within 90 days

Of 75,320 customers with sufficient follow-up, 2.28% ordered again within 90 days. The first purchase is the first observed in the file.

![Repeat buying within 90 days](figure-11.png)

### 12. Fixed follow-up across cohorts

For 55,907 customers observed for at least 180 days, cumulative repeat purchasing rose from 1.82% by day 30 to 3.11% by day 180.

![Fixed follow-up across cohorts](figure-12.png)

### 13. Segment quality and stability

The two-cluster solution reached a silhouette score of 0.717. Its agreement with the earlier cutoff was 0.914 on the adjusted Rand index. The split mainly captures order frequency.

![Segment quality and stability](figure-13.png)
