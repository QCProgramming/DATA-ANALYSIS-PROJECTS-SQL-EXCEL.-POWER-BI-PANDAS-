Data Quality & Analytics Automation Toolkit
Overview
The Data Quality & Analytics Automation Toolkit is a desktop application built with Python that automates the process of importing, profiling, validating, cleaning, analyzing, visualizing, and reporting on datasets.

The toolkit transforms raw datasets into analyst-ready deliverables with minimal manual effort.

Features
Data Import
Supports:

CSV Files
Excel Files (.xlsx, .xls)
JSON Files
CSV URLs
Public HTML Tables
Data Profiling
Automatically generates:

Row Count
Column Count
Data Types
Missing Values
Duplicate Detection
Summary Statistics
Data Dictionary
Creates documentation for every column:

Column Name
Data Type
Null Count
Unique Values
Data Health Score
Calculates:

Missing Data %
Duplicate Data %
Overall Health Score
Data Validation
Checks:

Missing Values
Duplicate Values
Data Consistency
Data Cleaning
Automatically:

Removes Duplicates
Fills Missing Values
Converts Numeric Text Fields
Analysis
Generates:

Correlation Analysis
Business KPIs
Insights
Recommendations
Executive Summary
Visualization
Creates:

Histograms
Bar Charts
Correlation Heatmaps
Other Data Visualizations
Reporting
Generates:

PDF Report
Column Report
Chart Report
Exporting
Automatically exports:

Clean Dataset
Reports
Charts
Logs
Project Folder Structure
Each analysis generates:

Desktop/

Project_Name/

├── raw_data ├── exports ├── reports ├── charts ├── logs └── documentation

Installation
Clone Repository:

git clone <repo>
Navigate:

cd Data_Quality_Analytics_Toolkit
Run:

Launch.bat
The application automatically:

Creates Virtual Environment
Installs Requirements
Launches GUI
Requirements
Python 3.12
pandas
numpy
matplotlib
seaborn
openpyxl
reportlab
requests
lxml
html5lib
beautifulsoup4
Usage
Launch Application
Enter Project Name
Select Dataset OR Enter Data URL
Run Analysis
Review Generated Deliverables
Supported Inputs
Local Files
CSV
XLSX
XLS
JSON
URLs
Direct CSV URLs
Public HTML Tables
Example URL
https://raw.githubusercontent.com/mwaskom/seaborn-data/master/tips.csv
Technologies Used
Python
Pandas
NumPy
Matplotlib
Seaborn
Tkinter
ReportLab
Future Enhancements
Power BI Export
Advanced Web Data Extraction
Machine Learning Models
Database Connectivity
Cloud Storage Integration
Author
Quam Christian
