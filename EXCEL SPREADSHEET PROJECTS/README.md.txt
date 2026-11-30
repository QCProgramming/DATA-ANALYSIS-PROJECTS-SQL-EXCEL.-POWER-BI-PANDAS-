# Excel Data Analysis Portfolio: Layoffs & Bike Sales

This repository showcases two end-to-end exploratory data analysis projects built in **Microsoft Excel**. For both datasets, I cleaned and organized raw records into structured working sheets, built Pivot Tables and Pivot Charts to uncover underlying patterns, and designed interactive dashboards to make the findings easy to explore.

---

## Project 1: Global Layoffs Industry Analysis

### Overview & Objective
In this project, I dug into a layoffs spreadsheet to look for patterns and clues explaining **which industries are laying off more or fewer people—and why**. Instead of treating layoffs as random events, I grouped and compared workforce reductions across industries, company stages, locations, and timelines to see where cuts were concentrated and what business pressures lined up with them.

### What I Did in Excel
- **Data Cleaning & Prep:** Standardized industry labels, dates, and numeric fields on a dedicated working tab so records aggregated cleanly without duplicate or misgrouped categories.
- **Pivot Tables & Pivot Charts:** Built Pivot Tables breaking down total layoffs and layoff frequency by industry, company stage, funding/size context, and time period, pairing them with Pivot Charts to compare hardest-hit sectors against more resilient ones.
- **Dashboard Reporting:** Combined the core industry breakdown charts into a single dashboard view so a reader can immediately spot which sectors saw heavy downsizing versus minimal cuts.

### Key Angles Explored
- **Industry Vulnerability:** Compared high-layoff industries against low-layoff industries to spot structural clues (such as over-hiring during rapid growth phases, sensitivity to interest rates, or consumer spending shifts).
- **Concentration vs. Frequency:** Separated industries driven by a few massive corporate cuts from sectors experiencing widespread, smaller layoffs across many companies.

---

## Project 2: Bike Sales Customer Demographic Analysis

### Overview & Objective
For the Bike Sales dataset (`1,000` customer records), my goal was straightforward: figure out **which customer demographics are buying bikes, which ones aren't, and why**. Using customer profile attributes—such as homeownership, income, commute distance, age, career, and education—I broke down how different groups behave when deciding whether to purchase a bike.

### What I Did in Excel
- **Workbook Organization:** Kept the original dataset intact (`ORIGINAL BIKE_BUYERS`) while building a clean, analysis-ready sheet (`WORKABLE SHEET`) for Pivot Table modeling.
- **Demographic Pivot Tables & Pivot Charts:** Created targeted Pivot Tables and Pivot Charts across key customer segments—including **Home Owner Bike Purchases**, **Regions**, and **Career & Education**—to compare buyers (`Yes`) against non-buyers (`No`).
- **Executive Dashboard:** Built a centralized `DASHBOARD` sheet bringing the main demographic charts together for side-by-side comparison.

### Key Findings from the Data
- **Overall Purchase Split:** Out of **1,000** total customers, **481 (`48.1%`)** purchased a bike while **519 (`51.9%`)** did not.
- **Homeownership Breakdown:** Homeowners make up the majority of the customer base (**683** homeowners vs. **317** non-homeowners) and account for **325** of the **481** total bike sales (`67.6%` of all buyers), compared to **156** purchases (`32.4%`) from non-homeowners.
- **Conversion Rate Insight:** Even though homeowners generate more total unit sales, the *rate* at which each group buys is nearly identical—**47.6%** (`325 / 683`) of homeowners buy a bike versus **49.2%** (`156 / 317`) of non-homeowners. This shows that higher sales volume from homeowners comes from audience size rather than stronger individual buying intent, pointing to practical factors like commute distance, income level, and lifestyle needs as the real differentiators.

---

## Tools & Excel Features Used
- **Microsoft Excel**
- **Pivot Tables & Multi-Dimensional Grouping**
- **Pivot Charts (Bar, Column & Comparative Views)**
- **Interactive Dashboard Layout & Reporting**
- **Data Cleaning, Standardization & Conversion Rate Analysis**

## Repository Structure
- `layoffs-analysis/` — Layoffs Excel workbook (`.xlsx`), dashboard PDF/screenshots
- `bike-sales-analysis/` — Bike Sales Excel workbook (`.xlsx`), dashboard PDF/screenshots
- `README.md` — Combined overview, methodology, and findings for both projects