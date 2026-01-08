
# 🍫 Chocolate Sales – Customer Sales Analytics Project

## Overview
This project analyzes chocolate sales data to identify **revenue, shipment volume, and profitability trends** across products, regions, and time. The goal was to simulate real-world analysis performed in a **Customer Sales Analyst / Business Analyst** role, using Python for data preparation and Excel for reporting and visualization.

## Objectives
- Clean and prepare raw sales data for analysis
- Analyze revenue vs. shipment volume by product and region
- Model estimated costs and profitability
- Identify top-performing products, key markets, and monthly trends
- Create Excel-ready outputs for business reporting

## Tools & Technologies
- Python (Pandas)
- Excel (Pivot Tables, Charts)
- VS Code
- Git / GitHub

## Dataset
- Source: Public Kaggle dataset (Chocolate Sales)
- Key Fields:
  - Product
  - Country
  - Sales Amount (Revenue)
  - Boxes Shipped (Volume)
  - Date

## Methodology

### Data Cleaning
- Removed currency symbols and converted sales amounts to numeric values
- Converted date fields to datetime format
- Standardized data types and handled missing values

### Feature Engineering
- Created a `YearMonth` field to support monthly trend analysis
- Modeled Cost as 70% of revenue to simulate margins
- Calculated Profit as Revenue minus Cost

### Analysis
- Revenue and profit by product
- Revenue by country
- Monthly revenue trends
- Revenue vs. shipment volume comparisons

### Reporting
- Exported a cleaned dataset for Excel
- Built pivot tables and charts to communicate insights clearly

## Key Insights
- Some products generate high revenue but lower profitability, highlighting margin differences
- A small number of regions account for the majority of total revenue
- Monthly sales trends reveal periods of stronger and weaker performance

Monthly sales trends reveal periods of stronger and weaker performance
