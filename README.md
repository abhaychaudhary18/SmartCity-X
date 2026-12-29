# 🚦 SmartCityX – Traffic Analytics & Prediction Dashboard

**An interactive traffic analytics platform powered by Apache Spark, PySpark, Machine Learning, and Streamlit.**

SmartCityX is a data-driven traffic analytics project designed to explore, analyze, and understand traffic patterns using historical traffic and weather data. It provides an interactive dashboard to visualize traffic volume trends, identify rush hours, analyze weather-related traffic patterns, and explore large datasets.

## 📊 Project Dashboard

The Streamlit dashboard provides an interactive interface for exploring traffic data and generating meaningful insights.

### Dashboard Preview

- Traffic records and key statistical metrics
- Average and maximum traffic volume
- Traffic volume trends over time
- Average traffic by weather conditions
- Rush-hour traffic analysis
- Traffic volume distribution
- Interactive dataset explorer with filtering options

## ✨ Key Features

### 1. Traffic Analytics
- Analyze historical traffic records.
- Calculate average and maximum traffic volume.
- Explore traffic patterns over different time periods.

### 2. Weather-Based Analysis
- Analyze traffic volume under different weather conditions.
- Compare traffic patterns across Clear, Clouds, Rain, Fog, Snow, and other weather categories.
- Apply weather-condition filters.

### 3. Rush-Hour Analysis
- Identify peak traffic hours throughout the day.
- Analyze hourly traffic volume.
- Understand daily traffic patterns.

### 4. Data Visualization
- Interactive charts and graphs.
- Traffic volume trends over time.
- Weather-wise traffic comparison.
- Traffic volume distribution analysis.

### 5. Dataset Explorer
- Explore filtered traffic records.
- Filter records by weather conditions and date range.
- View important attributes such as date, traffic volume, temperature, rainfall, snowfall, and cloud coverage.

## ⚙️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Apache Spark | Distributed data processing |
| PySpark | Big data analytics |
| Spark SQL | Structured data querying |
| Spark MLlib | Machine learning |
| Streamlit | Interactive dashboard |
| Plotly | Data visualization |
| Pandas | Data manipulation |

## 🤖 Machine Learning Models

The project includes implementations and practical exploration of multiple machine learning algorithms:

- Linear Regression
- Decision Tree
- Logistic Regression
- Support Vector Machine (SVM)
- Gaussian Naive Bayes
- K-Means Clustering

These models support the project's machine learning and analytical workflow.

## 📁 Project Structure

```text
SmartCityX/
│
├── dashboard.py
│
├── spark/
│   ├── ml/
│   │   ├── traffic_decision_tree.py
│   │   ├── traffic_kmeans.py
│   │   ├── traffic_linear_regression.py
│   │   ├── traffic_logistic_regression.py
│   │   ├── traffic_naive_bayes.py
│   │   └── traffic_svm.py
│   │
│   ├── rdd/
│   │   ├── rdd_transformations.py
│   │   └── traffic_rdd.py
│   │
│   └── sql/
│       ├── groupby_sum.py
│       ├── join.py
│       ├── order_by.py
│       ├── sql_aggregates.py
│       ├── sql_join.py
│       ├── sql_orderby.py
│       ├── sql_wildcard.py
│       ├── traffic_sql.py
│       └── where_filter.py
│
└── README.md
```

## 🚀 Getting Started

### Prerequisites

- Python 3.10+
- Apache Spark
- Java 17+
- pip

### Installation

**1. Clone the repository**

```bash
git clone https://github.com/abhaychaudhary18/SmartCityX.git
```

**2. Navigate to the project directory**

```bash
cd SmartCityX
```

**3. Install dependencies**

```bash
pip install streamlit pandas plotly pyspark
```

**4. Run the dashboard**

```bash
python -m streamlit run dashboard.py
```

**5. Open in your browser**

```text
http://localhost:8501
```

## 📈 Sample Dashboard Insights

The current dashboard displays:

- **48,204** traffic records
- **3,259.8** average traffic volume
- **7,280** maximum traffic volume

The dashboard also provides historical traffic trends, weather-based comparisons, rush-hour patterns, and an interactive view of the dataset.

*These figures represent the dataset currently displayed in the dashboard.*

## 🎯 Project Objectives

- Understand historical traffic patterns through data analytics.
- Explore the relationship between weather conditions and traffic volume.
- Identify peak traffic hours.
- Apply distributed data processing using Apache Spark.
- Experiment with machine learning algorithms for traffic analysis.
- Present analytical insights through an interactive dashboard.

<img width="1672" height="941" alt="image" src="https://github.com/user-attachments/assets/abc1a434-cf19-4dfe-832d-a2ed03ac1529" />



## 👨‍💻 Author

**Abhay Chaudhary**

B.Tech – Computer Science and Engineering (Data Science)

- GitHub: [@abhaychaudhary18](https://github.com/abhaychaudhary18)
- LinkedIn: [Abhay Chaudhary](https://linkedin.com/in/abhay-chaudhary042)

---

⭐ If you find this project interesting, consider giving it a star!
