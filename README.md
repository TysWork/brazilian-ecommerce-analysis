# Brazilian E-Commerce Sales and Customer Satisfaction Analysis

## Project Overview

This project analyzes the Brazilian Olist e-commerce dataset using MariaDB, SQL, and Python. The goal is to understand marketplace performance across revenue trends, product categories, delivery performance, customer reviews, payment behavior, sellers, and geography.

The analysis focuses on delivered orders to avoid including canceled or unavailable orders in revenue and performance metrics.

## Tools Used

* SQL
* MariaDB / MySQL
* Python
* Pandas
* Tableau
* Git / GitHub

## How to Run

1. Install MariaDB and the required Python packages:

```bash
sudo apt update
sudo apt install mariadb-server mariadb-client python3-mysqldb python3-pandas
```

2. Start MariaDB:

```bash
sudo service mariadb start
```

3. Check that the username and password match in `database/setup_user.sql`, `scripts/load_data.py`, and `scripts/export_data.py`.

4. Create the database and user:

```bash
sudo mariadb < database/setup_user.sql
```

5. Test the login:

```bash
mysql -u olist_user -p olist_ecommerce
```

Enter the password stored in `DB_CONFIG`.

6. Exit the MariaDB client:

```sql
EXIT;
```

7. Download the [Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) and extract the CSV files in `data/raw/`.

8. From the project root, create the database tables and load the data:

```bash
python3 scripts/load_data.py
```

9. Connect to MariaDB and execute the desired SQL files in the `analysis/` directory.

10. To export all query data into separate CSV files into `data/processed/`: 

```bash
python3 scripts/export_data.py
```

## Business Questions

This project is organized around seven business questions:

1. What are the overall marketplace KPIs for delivered orders?
2. How did revenue, order volume, and average order value change over time?
3. Which product categories generated the most revenue?
4. How do customer review scores differ between on-time and late deliveries?
5. Which payment methods are most common, and how much revenue do they represent?
6. Which sellers generated the most revenue and order volume, and how does seller revenue relate to customer review scores?
7. Which customer states/cities generated the most orders and revenue?

## Data Preparation Notes

Product categories were translated from Portuguese to English using the product category translation table.

Products with missing category names were grouped as `Unknown` instead of being removed. These represented 1,537 delivered order items, or about 1.4% of delivered items and 1.3% of delivered GMV, so they were retained to keep revenue totals consistent.

Most analysis queries filter to delivered orders using:

```sql
WHERE o.order_status = 'delivered'
```

This keeps revenue, delivery, and review analysis focused on completed customer orders.

## Database Schema

The database contains the following main tables:

* `customers`
* `orders`
* `order_items`
* `order_payments`
* `order_reviews`
* `products`
* `product_translation`
* `sellers`
* `geolocation`

Key relationships used in the analysis:

* `orders.customer_id = customers.customer_id`
* `orders.order_id = order_items.order_id`
* `orders.order_id = order_reviews.order_id`
* `orders.order_id = order_payments.order_id`
* `order_items.product_id = products.product_id`
* `order_items.seller_id = sellers.seller_id`
* `products.product_category_name = product_translation.product_category_name`

## Tableau Dashboards

Two interactive dashboards were developed to visualize the results of the SQL analysis and provide insights into marketplace performance, operational efficiency, and customer satisfaction.

[View the interactive Tableau dashboards](https://public.tableau.com/views/ecommerce1_17984507477010/SalesMarketplacePerformance?:language=en-US&:sid=&:redirect=auth&:display_count=n&:origin=viz_share_link)

### Sales & Marketplace Performance

This dashboard provides an overview of marketplace performance, including monthly revenue trends such as product revenue, order volume, average order value, product category performance, and geographic revenue distribution.

![Sales Dashboard](tableau/screenshots/sales_marketplace.png)

### Operations & Customer Experience

This dashboard provides an overview of operational performance and customer satisfaction, highlighting delivery efficiency, differences in review scores between on-time and late deliveries, top-performing sellers by product revenue, and the relationship between seller revenue and their average review scores.

![Operations Dashboard](tableau/screenshots/operations_customer_experience.png)

### Visualization Methodology 
* **Logarithmic revenue scale:** Product revenue was displayed on a logarithmic scale because it was highly right-skewed. With a linear scale, low-revenue sellers were tightly clustered together, making observations and potential relationships difficult to distinguish. 

* **Minimum review threshold:** Sellers with fewer than 10 reviewed orders were removed from the scatter plot because a small number of reviews may not correctly reflect a seller's overall performance. This allows for more meaningful comparisons between sellers. 

* **Reference Lines:** Average product revenue (R$9,717) and average seller review score (4.17) were included as reference lines to allow for comparison between sellers.

* **Review aggregation:** Multiple reviews for the same order were averaged into a single score. Each reviewed order was counted once per seller, preventing orders with multiple items or reviews from disproportionately influencing seller ratings.
* **Review Attribution:** Reviews are associated with orders rather than individual sellers. Orders with multiple sellers may therefore contribute the same review score to each seller's average. 
* **Revenue calculation:** Seller revenue includes all delivered orders, regardless of whether they received a customer review. 

## Analysis

### 1. KPI Overview

**Business question:**
What are the overall marketplace KPIs for delivered orders?

**SQL file:**
`analysis/01_kpi_overview.sql`

**Metrics included:**

* Total delivered orders
* Total unique customers
* Total sellers
* Total items sold
* Product revenue
* Freight revenue
* GMV
* Average order value
* Average items per order

**Finding:**

The delivered-order dataset includes 96,478 completed orders, 93,358 customers, and 2,970 sellers. Delivered orders generated R$13.22M in product revenue, R$2.20M in freight revenue, and R$15.42M in total GMV. The average order value was R$159.83, with an average of 1.14 items per order.

| Metric | Value |
|---|---:|
| Total delivered orders | 96,478 |
| Total customers | 93,358 |
| Total sellers | 2,970 |
| Total product revenue | R$13,221,498.11 |
| Total freight | R$2,198,275.64 |
| Total GMV | R$15,419,773.75 |
| Average items per order | 1.14 |
| Average order value | R$159.83 |

---

### 2. Revenue Trends

**Business question:**
How did revenue, order volume, and average order value change over time?

**SQL file:**
`analysis/02_revenue_trends.sql`

**Metrics included:**

* Monthly delivered orders
* Monthly items sold
* Monthly product revenue
* Monthly freight revenue
* Monthly GMV
* Monthly average order value

**Finding:**

Monthly GMV and order volume increased substantially from early 2017 through 2018, showing marketplace growth over time. Revenue changes were mostly driven by changes in order volume, while average order value stayed within a narrower range and fluctuated month to month. The earliest months appear to contain limited activity, so they should be interpreted cautiously in comparison to later months. 

---

### 3. Category Performance

**Business question:**
Which product categories generated the most revenue?

**SQL file:**
`analysis/03_category_performance.sql`

**Metrics included:**

* Product category
* Total orders
* Total items sold
* Product revenue
* Freight revenue
* GMV
* Average item price

**Finding:**

The highest revenue categories were `health_beauty`, `watches_gifts`, `bed_bath_table`, `sports_leisure`, and `computers_accessories`. `health_beauty` led all categories with R$1.23M in product revenue and R$1.41M in GMV across 8,647 total orders.

Revenue was concentrated in high-volume categories rather than high-price categories alone. For example, `computers` had the highest average item price of R$1,098.92, but only had 177 delivered orders. In comparison, `health_beauty` had a much lower average item price of R$130.28 but generated more revenue because of its much higher volume.

| Category | Total Orders | Items Sold | Product Revenue | GMV | Avg Item Price |
|---|---:|---:|---:|---:|---:|
| health_beauty | 8,647 | 9,465 | R$1,233,131.72 | R$1,412,089.53 | R$130.28 |
| watches_gifts | 5,495 | 5,859 | R$1,166,176.98 | R$1,264,333.12 | R$199.04 |
| bed_bath_table | 9,272 | 10,953 | R$1,023,434.76 | R$1,225,209.26 | R$93.44 |
| sports_leisure | 7,530 | 8,431 | R$954,852.55 | R$1,118,256.91 | R$113.25 |
| computers_accessories | 6,530 | 7,644 | R$888,724.61 | R$1,032,723.77 | R$116.26 |
---

### 4. Delivery Performance and Review Scores

**Business question:**
How do customer review scores differ between on-time and late deliveries?

**SQL file:**
`analysis/04_delivery_reviews.sql`

**Metrics included:**

* Delivery status
* Total orders
* Average review score
* Average delivery days
* Average days early or late

**Data Preparation** 
* An index was created on order_reviews.order_id to improve join performance when analyzing customer reviews and seller performance.

**Finding:**

Delivery performance showed a clear difference in customer satisfaction. Orders delivered on time or early had an average review score of 4.30, while late orders averaged 2.57.

Most delivered orders arrived on time or early, with 87,751 on-time/early orders compared with 7,613 late orders. On-time/early deliveries took 10.81 days on average and arrived 13.70 days before the estimated delivery date. Late deliveries took 31.34 days on average and arrived 8.77 days after the estimated delivery date.

This suggests that late delivery was strongly associated with lower customer review scores. The delivery analysis includes delivered orders with customer reviews and valid actual and estimated delivery dates. 

---

### 5. Payment Behavior

**Business question:**
Which payment methods are most common, and how much payment value do they represent?

**SQL file:**
`analysis/05_payment_behavior.sql`

**Metrics included:**

* Payment type
* Number of payments
* Total payment value
* Total orders
* Average payment value
* Number of installments

**Finding:**

Credit cards were the most commonly used payment method, accounting for 74,586 payment records across 74,304 delivered orders. Boleto was the second most common payment method, with 19,191 payment records.

Credit cards generated R$12.10M in total payment value, representing approximately 78.46% of all payment value, followed by Boleto at R$2.77M. Credit cards also had the highest average payment value at R$162.24, while vouchers had the lowest at R$62.45.

These findings highlight the marketplace's reliance on credit cards for both transaction volume and payment value.

Credit card installment behavior revealed that higher payment values were generally associated with a greater number of installments. Single-installment payments were the most common, with 24,759 payment records and an average payment value of R$95.60. Ten-installment payments had an average payment value of R$410.54 and accounted for R$2.11M in total payment value. 

This suggests that customers are more likely to spread higher-value purchases across multiple installments, highlighting the potential significance of flexible payment options in the marketplace.

| Payment Method | Payment Count | Total Orders | Total Payment Value | Average Payment Value |
|---|---:|---:|---:|---:|
| Credit Card | 74,586 | 74,304 | R$12,101,094.88 | R$162.24 |
| Boleto | 19,191 | 19,191 | R$2,769,932.58 | R$144.33 |
| Voucher | 5,493 | 3,679 | R$343,013.19 | R$62.45 |
| Debit Card | 1,486 | 1,485 | R$208,421.12 | R$140.26 |
---

### 6. Seller Performance

**Business question:**
Which sellers generated the most revenue and order volume, and how does seller revenue relate to customer review scores?

**SQL file:**
`analysis/06_seller_performance.sql`

**Metrics included:**

* Seller ID
* Seller state
* Total orders
* Total items sold
* Product revenue
* GMV
* Average review score
* Seller city 
* Reviewed orders

**Finding:**

Seller performance varied by both revenue and order volume. Some sellers generated high revenue with fewer orders, while others had larger order counts but lower average revenue per order. This suggests that seller performance depends on both sales volume and the value of products sold.

Among sellers with at least 10 reviewed orders, the average seller review score was 4.17 and average product revenue was R$9,717. These averages were used as benchmarks to compare seller performance across revenue and customer satisfaction.

| Seller ID | City | State | Orders | Items Sold | Product Revenue | GMV |
|---|---|---:|---:|---:|---:|---:|
| 4869f7a5dfa277a7dca6462dcf3b52b2 | guariba | SP | 1,124 | 1,148 | R$226,987.93 | R$247,007.06 |
| 53243585a1d6dc2643021fd1853d8905 | lauro de freitas | BA | 348 | 400 | R$217,940.44 | R$230,797.02 |
| 4a3ca9315b744ce9f8e9374361493884 | ibitinga | SP | 1,772 | 1,949 | R$196,882.12 | R$231,220.43 |
| fa1c13f2614d7b5c4749cbc52fecda94 | sumare | SP | 578 | 579 | R$190,917.14 | R$200,833.50 |
| 7c67e1448b00f6e969d365cea6b010ab | itaquaquecetuba | SP | 973 | 1,355 | R$186,570.05 | R$237,806.69 |

---

### 7. Geographic Sales Analysis

**Business question:**
Which customer states/cities generated the most orders and revenue?

**SQL file:**
`analysis/07_geographic_sales.sql`

**Metrics included:**

* Customer state
* Customer city
* Total orders
* Total customers
* Total items sold
* Product revenue
* GMV
* Average order value
* Average freight per order
* Average items per order 
* Product revenue share (%)

**Finding:**

São Paulo generated the highest product revenue and GMV, followed by Rio de Janeiro and Minas Gerais. These three states accounted for 63.38% of total product revenue, with São Paulo alone contributing 38.33%.

São Paulo's revenue was volume-driven rather than order-value-driven. Despite having the lowest average order value of R$142.46, it generated the most revenue due to its significantly higher order volume. 

Paraíba recorded the highest average order value at R$266.61, driven by higher spending on products and an average freight charge of R$48.84 per order. The average items per order remained consistent across states, generally ranging between 1.10 and 1.20. This suggests that differences in average order value were primarily associated with product prices and freight charges rather than purchase quantities. 

| State | Total Orders | Product Revenue | GMV | Revenue Share|
|---|---:|---:|---:|---|
| SP | 40,501 | R$5,067,633.16 | R$5,769,703.15 | 38.33% |
| RJ | 12,350 | R$1,759,651.13 | R$2,055,401.57 | 13.31% |
| MG | 11,354 | R$1,552,481.83 | R$1,818,891.67 | 11.74% |

---

## Key Findings

1. **Revenue growth appeared to be driven more by order volume than by higher average order value.**  
   Delivered orders generated R$15.42M in GMV across 96,478 orders. Monthly GMV increased substantially from 2017 into 2018, while average order value stayed relatively stable for most full months. This suggests growth was driven more by increased order volume than by customers placing much larger orders.

2. **Top revenue categories were high-volume categories, not necessarily the highest-price categories.**  
   `health_beauty`, `watches_gifts`, `bed_bath_table`, `sports_leisure`, and `computers_accessories` generated the most product revenue. Although `computers` had a much higher average item price, its lower order volume kept its total revenue below the leading categories.

3. **Late delivery was strongly associated with lower customer review scores.**  
   Orders delivered on time or early averaged a 4.30 review score, while late orders averaged 2.57. Late deliveries also took much longer on average, suggesting delivery performance was closely tied to customer satisfaction.

4. **Marketplace activity was geographically concentrated.**  
   São Paulo led all customer states with 40,501 delivered orders and R$5.77M in GMV, far ahead of Rio de Janeiro and Minas Gerais. This shows that demand was heavily concentrated in Brazil’s largest customer markets.
## Next Steps

Future improvements could include:

* Analyze whether repeat customers are more valuable than one-time customers
* Compare freight costs against review scores and order value
* Identify product categories with high revenue but low customer satisfaction
* Add month-over-month revenue growth using window functions

