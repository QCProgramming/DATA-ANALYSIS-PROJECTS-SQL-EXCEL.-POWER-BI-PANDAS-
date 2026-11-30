# SQL Data Analysis Portfolio

## 📌 Overview
A collection of end-to-end exploratory data analysis (EDA) and relational database projects built with **SQL**. These projects demonstrate database schema design, data validation, and business intelligence querying across two domains—music catalog analytics and retail bookstore operations—without relying on external BI visualization tools.

---

## 🛠️ Tools & Technologies
* **Database / SQL Dialects:** MySQL, PostgreSQL, SQLite, T-SQL
* **SQL Client:** DBeaver / MySQL Workbench
* **Core SQL Techniques:** Joins, Aggregations, Subqueries, Common Table Expressions (CTEs), Window Functions, Self-Joins, Date Functions, Data Cleaning & Validation

---

## 📂 Featured Projects

### 1. Spotify Music Data Analysis Using SQL
An exploratory data analysis project examining a Spotify music catalog dataset to uncover trends across tracks, artists, albums, genres, popularity, and audio characteristics.

#### **Database Setup & Preparation**
* Initialized a structured music catalog database and imported the raw Spotify dataset (`CSV`).
* Validated non-null, unique track identifiers and standardized text formatting across artist and genre fields.
* Identified and resolved duplicate track entries to preserve analytical integrity.

#### **Key Analytical Areas**
* **Catalog Size & Diversity:** Measured total tracks, unique artists, and genre distribution across the dataset.
* **Popularity & Ranking Trends:** Identified top-performing tracks, breakout artists, and high-engagement genres using aggregations and ranking queries.
* **Audio Feature Profiling:** Analyzed distributions and averages of key Spotify audio metrics (e.g., danceability, energy, tempo, valence, acousticness) across different genres and popularity tiers.
* **Explicit vs. Non-Explicit Breakdown:** Compared catalog share and average popularity scores between explicit and clean releases.

---

### 2. Bookstore Analytics with SQL
A relational database and business analytics project modeling bookstore sales, inventory, customer behavior, and marketing performance across four normalized tables (`books`, `customers`, `orders`, `marketing_spend`).

#### **Database Schema & Setup**
* Designed a normalized 4-table relational schema (`books`, `customers`, `orders`, `marketing_spend`) linked via primary and foreign key constraints.
* Populated transactional and acquisition cost records while enforcing referential integrity across customer orders and marketing spend.

#### **Key Analytical Areas & Sample Queries**
* **Book Performance & Revenue:** Ranked titles by total units sold and gross revenue using multi-table `JOIN` and `GROUP BY` aggregations.
* **Low-Stock Inventory Alerts:** Flagged titles with stock levels below 15 units to prevent stockouts.
* **RFM Customer Segmentation:** Built Common Table Expressions (CTEs) to evaluate customer **Recency** (days since last purchase), **Frequency** (order count), and **Monetary** value (total spend).
* **Marketing ROI & Customer Profitability:** Calculated net profit per customer by comparing lifetime order revenue against customer acquisition cost (`marketing_spend`).
* **Monthly Sales Trends & AOV:** Tracked monthly revenue seasonality and computed overall Average Order Value (AOV).
* **Retention, Churn & Market Basket Analysis:** Identified repeat buyers, flagged churned customers inactive for over 365 days, and used self-joins to surface books frequently bought together.

```sql
-- Sample Query: Bookstore RFM Customer Segmentation
WITH customer_metrics AS (
    SELECT 
        c.customer_id, 
        c.name, 
        MAX(o.order_date) AS last_order, 
        COUNT(o.order_id) AS frequency, 
        SUM(o.quantity * b.price) AS monetary 
    FROM customers c 
    JOIN orders o ON c.customer_id = o.customer_id 
    JOIN books b ON o.book_id = b.book_id 
    GROUP BY c.customer_id, c.name
)
SELECT 
    *, 
    DATEDIFF(DAY, last_order, '2024-07-01') AS recency_days 
FROM customer_metrics;