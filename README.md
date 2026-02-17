# Data Professionals Salary Dashboard

A comprehensive data analysis and visualization project focused on salaries of data professionals worldwide. This project is based on the **Imensão de Dados Python II** course from Alura.

## 📋 Project Overview

This repository contains a complete data analysis pipeline for exploring and visualizing salary information for data professionals. The project demonstrates data cleaning, formatting, exploratory analysis, and interactive visualization techniques using Python.

## 🎯 Features

- **Interactive Dashboard**: Built with Streamlit for real-time data exploration
- **Data Cleaning & Formatting**: Comprehensive data preprocessing with null value handling
- **Exploratory Data Analysis**: Statistical analysis and data insights
- **Advanced Visualizations**: Interactive charts and maps using Plotly
- **Filtering System**: Multiple filters for salary data (year, experience level, contract type, company size)

## 📁 Project Structure

```
.
├── app.py                          # Main Streamlit application
├── salaries_cleaned.csv            # Cleaned salary dataset
├── requirements.txt                # Python dependencies
├── README.md                       # This file
└── DataExamples/                   # Learning notebooks
    ├── AnalisesDataExamples.ipynb   # Data analysis examples
    ├── FormatacionDataExamples.ipynb # Data formatting techniques
    └── graphicsDataExamples.ipynb    # Visualization examples
```

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Installation

1. Clone this repository:
```bash
git clone https://github.com/Krokudo/data-salary-dashboard.git
cd data-salary-dashboard
```

2. Install required dependencies:
```bash
pip install -r requirements.txt
```

3. Ensure you have the `salaries_cleaned.csv` file in the project root directory.

## 💻 Usage

### Running the Dashboard

To launch the interactive Streamlit dashboard:

```bash
streamlit run app.py
```

The application will open in your default web browser at `http://localhost:8501`

### Using the Notebooks

To explore the learning notebooks with data examples:

```bash
jupyter notebook DataExamples/
```

Then open any of the `.ipynb` files to view data analysis examples, formatting techniques, and visualization methods.

## 📦 Dependencies

- **pandas** (2.2.3): Data manipulation and analysis
- **streamlit** (1.44.1): Interactive web application framework
- **plotly** (5.24.1): Interactive visualizations and charts
- **pycountry**: ISO country code conversion

Install all dependencies:
```bash
pip install -r requirements.txt
pip install pycountry
```

## 📊 Dashboard Features

### Main Metrics (KPIs)
- Average Salary (USD)
- Maximum Salary (USD)
- Total Job Listings
- Most Common Job Title

### Visualizations
1. **Top 10 Job Titles by Average Salary** - Horizontal bar chart
2. **Salary Distribution** - Histogram with frequency analysis
3. **Remote Work Ratio Distribution** - Donut chart
4. **Average Salary of Data Scientists by Country** - Interactive choropleth map

### Filters
Users can customize data by:
- **Year**: Filter by work year(s)
- **Experience Level**: Senior, Executive, Mid-level, Entry-level
- **Contract Type**: Full-time, Part-time, Contract, Freelance
- **Company Size**: Small, Medium, Large

## 📚 Learning Notebooks

### AnalisesDataExamples.ipynb
- Loading data from remote sources
- Data exploration with `head()`, `info()`, `describe()`, `shape`
- Column renaming for internationalization
- Value counting and analysis

### FormatacionDataExamples.ipynb
- Identifying and treating null values
- Imputation strategies (mean, median, forward fill, backward fill)
- Handling missing data with fixed values
- Data type conversions

### graphicsDataExamples.ipynb
- Creating various chart types (bar, histogram, box plot)
- Styling visualizations with matplotlib and seaborn
- Building interactive charts with plotly
- Geographic visualization with choropleth maps
- Data export to CSV

## 🔄 Data Processing Pipeline

1. **Data Loading**: Read CSV from local or remote sources
2. **Null Value Handling**: Remove or impute missing values
3. **Data Formatting**: Convert data types and replace values
4. **Encoding**: Convert ISO-2 country codes to ISO-3 for mapping
5. **Aggregation**: Calculate statistics and prepare data for visualization

## 📈 Data Features

The salary dataset includes:
- `work_year`: Year of employment
- `experience_level`: Professional experience level
- `employment_type`: Type of employment contract
- `job_title`: Position title
- `salary`: Salary in original currency
- `salary_currency`: Currency of salary
- `salary_in_usd`: Salary converted to USD
- `employee_residence`: Country where employee resides
- `remote_ratio`: Remote work ratio (0%, 50%, 100%)
- `company_location`: Country where company is located
- `company_size`: Size of the company

## 🎓 Course Information

This project is based on the **Imensão de Dados Python II** course from Alura, which covers:
- Data analysis with Python and pandas
- Data visualization techniques
- Interactive dashboards with Streamlit
- Best practices for data science workflows

**Last Updated**: February 2026
