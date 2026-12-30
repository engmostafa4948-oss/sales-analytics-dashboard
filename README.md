
# 📊 Sales Analytics Dashboard

## Project Overview

An interactive sales analytics dashboard built with Python
and Streamlit. The application processes, cleans, analyzes,
and visualizes sales data to provide business insights.

## Features

- CSV file upload
- Data cleaning and validation
- Missing values and duplicate handling
- Invalid data handling
- Interactive branch and product filters
- Sales performance indicators (KPIs)
- Best-selling product by revenue
- Best-performing branch by revenue
- Interactive data visualizations
- Sales data preview
- CSV report download
- Error handling

## Technologies Used

- Python
- Pandas
- Plotly
- Streamlit

## Key Performance Indicators

- Total Revenue
- Total Orders
- Total Units Sold
- Average Order Value
- Lowest Order Value
- Highest Order Value
- Best Product
- Best Branch

## Data Visualizations

- Revenue by Product (Bar Chart)
- Revenue by Branch (Pie Chart)
- Daily Sales Revenue (Line Chart)

## Project Structure

```text
sales_analytics/
├── app.py
├── main.py
├── sales.csv
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

Install the required libraries:

```bash
python -m pip install -r requirements.txt
```

## Run the Application

```bash
python -m streamlit run app.py
```

## Dataset Requirements

The CSV file must contain the following columns:

- order_id
- date
- product
- branch
- quantity
- price

Dates should use the YYYY-MM-DD format.

Each row represents one order. Prices and quantities
must be positive.

## Skills Practiced

- Python Programming
- Data Cleaning
- Data Analysis
- Data Visualization
- Data Validation
- Function-Based Programming
- Exception Handling
- Interactive Dashboard Development
- Code Refactoring

## Author

ENG\ Mostafa Abd El-Rahman
