# E-Commerce Sales & Profit Analysis

This is a practical data analysis project built using **Python, SQL, and Power BI**. I created it to practice cleaning raw retail order data, writing analytical SQL queries, and building an interactive dashboard to track sales and profit margins.

## What I Did in This Project

1. **Data Cleaning with Python (`analysis_pipeline.py`)**
   - Generated a 5,000-row sample retail order dataset (`raw_ecommerce_sales.csv`) containing intentional duplicate orders and missing profit values.
   - Used `pandas` and `numpy` to remove duplicate `Order_ID` entries, fill missing `Profit` values with the median, and save the clean file (`cleaned_ecommerce_sales.csv`).
   - Loaded the cleaned records into a local SQLite database (`ecommerce.db`).

2. **SQL Analysis (`sales_analysis.sql`)**
   - Checked overall business metrics (Total Sales, Total Profit, Orders, and Profit Margin %).
   - Analyzed monthly sales trends and regional performance using `GROUP BY`.
   - Used the `RANK()` window function to find the top 5 most profitable sub-categories.
   - Checked how discounts above 20% affected profit margins and caused losses on certain orders.

3. **Power BI Dashboard (`Ecommerce_Sales_Dashboard.pbix`)**
   - Connected `cleaned_ecommerce_sales.csv` to Power BI Desktop.
   - Created 4 DAX measures: `Total Sales`, `Total Profit`, `Orders`, and `Margin %`.
   - Added charts for monthly trends, sub-category sales, regional profit, and interactive slicers for `Category` and `Region`.

## Dashboard Preview

![Dashboard Preview](dashboard_preview.png)

## Files in This Repository

- `analysis_pipeline.py` - Python script for data generation, cleaning, and SQLite database creation.
- `sales_analysis.sql` - SQL queries used to explore trends, rankings, and discount losses.
- `requirements.txt` - Libraries needed to run the Python script (`pandas`, `numpy`).
- `PowerBI_Steps.txt` - Simple notes on the DAX formulas and charts used in Power BI.

## How to Run It

1. Install the required libraries:
   ```bash
   pip install -r requirements.txt
   ```
2. Run the Python script:
   ```bash
   python analysis_pipeline.py
   ```
3. Open `Ecommerce_Sales_Dashboard.pbix` in Power BI Desktop to view the dashboard.

## Contact

**Yash Mudgal**  
- GitHub: [github.com/yashmudgalsharmatech](https://github.com/yashmudgalsharmatech)  
- LinkedIn: [linkedin.com/in/yashmudgalsharma](https://linkedin.com/in/yashmudgalsharma)
