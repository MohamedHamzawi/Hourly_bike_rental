# Bike Sharing Data Exploration & Visualization

## 📌 Project Overview

This project focuses on exploring, analyzing, and visualizing the Bike Sharing Dataset to uncover patterns and insights related to bike rental demand.

The project follows a complete data analysis workflow, starting with data understanding and exploratory data analysis (EDA), followed by data preprocessing and visualization.

The final analysis will be presented through an interactive web application built using Streamlit.

**Note:** This project focuses on data exploration, statistical analysis, and visualization. It does not include predictive modeling.

## 🎯 Project Objectives

- Understand the dataset structure, features, and data quality.
- Perform exploratory data analysis (EDA) to identify trends, patterns, and relationships.
- Investigate how weather, time, and seasonal factors influence bike rental behavior.
- Identify missing values, inconsistencies, and potential data quality issues.
- Apply appropriate data preprocessing techniques using Scikit-learn pipelines.
- Create meaningful visualizations to communicate findings.
- Develop an interactive Streamlit application to present the analysis.
- ### Answer questions:
   - When are bikes most frequently rented?
   - What factors influence rental activity?
   - How do weather conditions affect demand?
   - How do customer behaviors differ?
   - What are the seasonal patterns?

## 📂 Dataset

The project uses the **Bike Sharing Dataset**, specifically the hourly rental data (`hour.csv`).

The dataset contains hourly records of bike rental counts along with temporal and environmental information.

### Main Features

| Feature | Description |
|---|---|
| `instant` | Record index |
| `dteday` | Date |
| `season` | Season (1: Spring, 2: Summer, 3: Fall, 4: Winter) |
| `yr` | Year |
| `mnth` | Month |
| `hr` | Hour of the day |
| `holiday` | Whether the day is a holiday |
| `weekday` | Day of the week |
| `workingday` | Whether the day is a working day |
| `weathersit` | Weather situation |
| `temp` | Normalized temperature |
| `atemp` | Normalized feeling temperature |
| `hum` | Normalized humidity |
| `windspeed` | Normalized wind speed |
| `casual` | Number of casual users |
| `registered` | Number of registered users |
| `cnt` | Total number of bike rentals |

## 🛠️ Technologies & Tools

- **Python** – Main programming language.
- **Pandas & NumPy** – Data manipulation and numerical operations.
- **Matplotlib & Seaborn** – Statistical data visualization.
- **Plotly** – Interactive visualizations.
- **Scikit-learn** – Data preprocessing and pipeline construction.
- **Streamlit** – Interactive web application.
- **Jupyter Notebook** – Data exploration and experimentation.
- **Git & GitHub** – Version control.
- **uv** – Python dependency and environment management.

## ⚙️ Project Workflow

The project follows these main stages:

1. **Data Understanding**
   - Dataset structure and feature descriptions.
   - Data types and statistical summaries.
   - Initial data quality assessment.

2. **Exploratory Data Analysis (EDA)**
   - Univariate analysis.
   - Bivariate and multivariate analysis.
   - Temporal and seasonal patterns.
   - Relationships between environmental conditions and rental demand.

3. **Data Preprocessing**
   - Missing value assessment.
   - Duplicate detection.
   - Data type corrections.
   - Feature transformations where appropriate.
   - Preprocessing pipelines using Scikit-learn.

4. **Data Visualization**
   - Statistical plots.
   - Comparative analysis.
   - Interactive visualizations.

5. **Streamlit Application**
   - Interactive data exploration.
   - Dynamic filtering.
   - Visualization dashboard.
   - Presentation of key findings.

## 🚀 Installation & Setup

### Prerequisites

- Python 3.12 or compatible version.
- Git.
- uv.

### 1. Clone the Repository

```bash
git clone <repository-url>
cd bike_sharing_project
```

### 2. Install Dependencies

```bash
uv sync
```

This automatically creates a virtual environment (if needed) and installs the dependencies specified in `uv.lock`.

### 3. Activate the Virtual Environment (Optional)

For Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Run the Application

Once the Streamlit application is implemented:

```bash
uv run streamlit run app.py
```

## 📁 Project Structure

```text
bike_sharing_project/
│
├── data/
│   └── hour.csv
│
├── notebooks/
│   └── exploration.ipynb
│
├── src/
│   ├── preprocessing.py
│   └── visualization.py
│
├── app.py
│
├── .gitignore
├── .python-version
├── pyproject.toml
├── uv.lock
└── README.md
```

*The project structure is subject to change as development progresses.*

## 📊 Results & Insights

Key findings, visualizations, and analytical conclusions will be documented here as the project develops.

## 👤 Author

**Mohamed Hamzawi**

Mechatronics Engineering Graduate | AI & Machine Learning Enthusiast

[GitHub Profile](https://github.com/MohamedHamzawi)