# Toy Store KPI & Sales Performance Report (Power BI)

## 📌 Project Overview
This interactive Power BI dashboard tracks key performance indicators (KPIs), sales trends, and profitability across multiple retail toy store locations. The goal of this project is to provide stakeholders with a clear view of revenue drivers, seasonal peaks, and inventory opportunities to support data-driven business decisions.

---

## 📊 Dashboard Preview
![Dashboard Overview](images/dashboard_overview.png)
*(Note: Replace `images/dashboard_overview.png` with the actual filename of your screenshot, or add additional screenshots if you built multiple report pages.)*

---

## 🎯 Key Business Questions Answered
* **Revenue & Profit Trends:** How are total sales, total orders, and profit margins trending month-over-month and year-over-year?
* **Product Category Performance:** Which toy categories (e.g., Toys, Arts & Crafts, Games, Electronics) drive the highest revenue versus the highest profit margin?
* **Store & Location Breakdown:** Which store locations and cities are outperforming targets, and where are sales lagging?
* **Seasonality:** Which months and days of the week experience peak customer demand?

---

## 🛠️ Data Preparation & Modeling
* **Data Cleaning (Power Query):** Standardized date formats, cleaned currency/numeric fields (`Price` and `Cost`), verified column data types, and checked for missing or duplicate records across transactional and lookup tables.
* **Data Modeling:** Built a **Star Schema** connecting the central `Sales` fact table to `Products`, `Stores`, and a dedicated `Calendar` dimension table using one-to-many relationships.
* **DAX Measures Created:**
  * `Total Orders` – Distinct count of transaction IDs
  * `Total Revenue` – Sum of units sold multiplied by retail price
  * `Total Cost` – Sum of units sold multiplied by product cost
  * `Total Profit` – Variance between Total Revenue and Total Cost
  * `Profit Margin %` – Ratio of Total Profit to Total Revenue
  * `Previous Month Revenue` & `MoM Revenue %` – Time-intelligence measures for tracking monthly growth

---

## 💡 Key Insights & Takeaways
*(Update these placeholders with the exact findings from your report)*
1. **Top Revenue Driver:** **[Category Name]** generated the highest overall revenue at **$[Amount]**, accounting for **[X]%** of total sales.
2. **Seasonal Peaks:** Sales consistently spiked during **[Month/Season, e.g., Q4 / December]**, highlighting the need to increase inventory ahead of holiday demand.
3. **Store Performance:** **[Top Store/City]** led all locations in total profit (**$[Amount]**), whereas **[Lower Store/City]** showed the lowest profit margin (**[X]%**), signaling an opportunity to review local product mix or pricing.

---

## 📂 Repository Contents
* `toy_store_kpi_report.pbix` – Interactive Power BI Desktop report file
* `toy_store_kpi_report.pdf` – Static PDF export of the dashboard
* `images/` – High-resolution screenshots of the report visuals