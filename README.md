# BizInsight

### AI-Powered Small Business Analytics Platform

BizInsight is an AI-powered business analytics application developed as part of the Introduction to Artificial Intelligence university course. It helps small businesses understand historical performance, forecast future sales, and identify actionable opportunities through data-driven recommendations.

**Analyze → Predict → Recommend**

## 1. Project Overview

Small businesses generate valuable operational data but often lack the tools to transform it into meaningful insights. BizInsight combines business analytics, machine learning and rule-based decision logic within a single application.

The project progresses from a non-AI forecasting baseline through model experimentation and evaluation to an integrated full-stack application.

## 2. Project Objectives

- Explore, clean and prepare real-world business datasets.
- Establish a non-AI forecasting baseline.
- Develop and compare machine learning forecasting models.
- Identify trends, seasonal patterns and business performance indicators.
- Generate actionable recommendations using analytical results and business rules.
- Integrate the analytical components into an interactive web application.
- Evaluate and test the system.

## 3. Main Features

| Feature | Description |
| --- | --- |
| Dataset Upload | Upload historical business data through CSV files. |
| Business Analytics | Analyze sales, revenue, trends and business performance. |
| Sales Forecasting | Predict future sales using machine learning. |
| Recommendation Engine | Generate suggestions based on historical patterns, predictions and business rules. |
| Interactive Dashboard | Present financial indicators, charts, forecasts and recommendations. |
| Model Evaluation | Compare forecasting approaches and evaluate experimental results. |

## 4. System Architecture

```mermaid
flowchart TD
    A[CSV Dataset] --> B[React and TypeScript Frontend]
    B <-->|REST API / JSON| C[FastAPI Backend]
    C --> D[Data Preprocessing]
    D --> E[Business Analysis]
    D --> F[ML Forecasting]
    E --> G[Recommendation Engine]
    F --> G
    E --> H[Structured Results]
    F --> H
    G --> H
    H --> C
```

The frontend handles user interaction and visualization. The FastAPI backend processes requests, executes Python analytical and machine learning components, and returns JSON responses. A serialization layer converts analytical outputs, including pandas DataFrames and NumPy values, into frontend-compatible data.

## 5. Technologies

| Area       |                       Technologies           |
| ---------- -------------------| --------------------------|
| Frontend                      | React, TypeScript         |
| Backend                       | Python, FastAPI, REST API |
| Data Processing               | pandas, NumPy             |
| Machine Learning              | scikit-learn              |
| Research and Experimentation  | Jupyter Notebook          |
| Data Visualization            | Matplotlib, Seaborn       |
| Testing                       | pytest                    |
| Version Control               | Git, GitHub               |

## 6. Datasets

Multiple datasets were used throughout the project to support initial research, baseline validation, machine learning experiments and business analysis.

### 6.1 Rossmann Store Sales

The initial real-world dataset was the Rossmann Store Sales dataset from Kaggle. It contains historical retail sales, store information, promotions, holidays and competition-related attributes.

It was used for data exploration, preprocessing, feature engineering and forecasting experiments.

**Source:** [Rossmann Store Sales — Kaggle](https://www.kaggle.com/competitions/rossmann-store-sales/data)


### 6.2 Synthetic Sales Dataset

A custom synthetic dataset was created to validate the initial non-AI forecasting baseline under controlled conditions. It supported manual calculations and automated tests.

**File:** `data/synthetic_sales.csv`

### 6.3 Retail Sales and Inventory Datasets

Later experiments introduced more recent retail sales and inventory data to support detailed business analysis, forecasting and recommendation generation.

| Dataset | File |
| --- | --- |
| Retail Sales | `retail_sales_ml_apl.csv` |
| Retail Inventory | `retail_inventory_ml_apl.csv` |

These datasets provide sales and inventory information relevant to product performance, store performance, revenue, costs and stock availability.

**Source:** [Retail Transactions and Stocks Data — Mendeley Data](https://data.mendeley.com/datasets/27x8mjm8k4/1)

**Author:** Jimmy Smith (2026)
**License:** CC BY 4.0

### 6.4 Data Preparation

The data preparation workflow includes cleaning, handling missing values, converting data types, processing dates, aggregating historical observations and preparing features for analysis and model training.

## 7. Artificial Intelligence and Analytical Workflow

### 7.1 Non-AI Baseline

The initial forecasting baseline predicts next-day sales using average historical sales for each store. Closed-store records and zero-sales days are excluded from the baseline calculation.

The baseline provides a reference against which more advanced forecasting approaches can be evaluated.

Expected synthetic dataset results:

| Store | Predicted Sales |
| --- | ---: |
| Store 1 | 1177.78 |
| Store 2 | 2177.78 |
| Store 3 | 588.89 |

Four automated baseline tests were implemented and successfully executed during the initial development stage.

### 7.2 Machine Learning Forecasting

The machine learning workflow explores forecasting approaches, including decision trees, using prepared historical data. Experiments compare model performance and investigate the suitability of different approaches for business sales prediction.

Model comparison outputs are stored in `results/`.

### 7.3 Business Analysis

The analytical component processes historical business data to identify sales trends, seasonal patterns and changes in business performance. Its outputs provide context for forecasting and recommendation generation.

### 7.4 Recommendation Engine

The recommendation engine combines analytical findings, forecasts and predefined business rules to generate actionable suggestions. The recommendation logic is evaluated separately from the forecasting models.

### 7.5 Evaluation

The project includes model comparison experiments, recommendation evaluation and a controlled AI experiment. These research activities support the assessment of forecasting performance and the usefulness of generated recommendations.

## 8. Project Structure

```text
.
├── .vscode/
├── bizinsight/
│   ├── app/
│   ├── data/
│   ├── docs/
│   ├── models/
│   ├── notebooks/
│   │   ├── models/
│   │   ├── 01_data_exploration.ipynb
│   │   ├── 02_exploratory_analysis.ipynb
│   │   ├── 03_decision_tree.ipynb
│   │   ├── 04_ml_workflow.ipynb
│   │   ├── 05_ml_experiments.ipynb
│   │   ├── 06_recent_retail_experiments.ipynb
│   │   ├── 07_business_analysis.ipynb
│   │   ├── 08_recommendation_engine.ipynb
│   │   ├── 09_recommendation_evaluation.ipynb
│   │   ├── 10_controlled_ai_experiment.ipynb
│   │   └── synthetic_sales.csv
│   ├── results/
│   │   ├── business_analysis/
│   │   ├── evaluation/
│   │   ├── experiments/
│   │   ├── recommendations/
│   │   ├── week9_model_comparison.csv
│   │   └── week11_final_model_comparison.csv
│   ├── src/
│   ├── tests/
│   ├── .gitignore
│   ├── README.md
│   └── requirements.txt
└── frontend/
```

Local generated directories such as `.venv/` and `.pytest_cache/` are omitted from this tree.

### 8.1 Directory Descriptions

| Directory | Purpose |
| --- | --- |
| `.vscode/` | Local editor configuration. |
| `bizinsight/app/` | Backend application and integration layer. |
| `bizinsight/data/` | Raw, synthetic and processed datasets. |
| `bizinsight/docs/` | Academic documentation, database schema, data model and baseline calculations. |
| `bizinsight/models/` | Machine learning model artifacts. |
| `bizinsight/notebooks/` | Research, exploratory analysis, model development and evaluation notebooks. |
| `bizinsight/notebooks/models/` | Model artifacts associated with notebook experiments. |
| `bizinsight/results/` | Generated analytical and experimental outputs. |
| `bizinsight/src/` | Core Python implementation, including preprocessing, analysis, forecasting and recommendation logic. |
| `bizinsight/tests/` | Automated tests and test documentation. |
| `frontend/` | React and TypeScript web application. |

### 8.2 Results Directory

| Path within `results/` | Purpose |
| --- | --- |
| `business_analysis/` | Business analytical outputs. |
| `evaluation/` | Evaluation results. |
| `experiments/` | Experimental outputs. |
| `recommendations/` | Recommendation engine outputs. |
| `week9_model_comparison.csv` | Intermediate model comparison results. |
| `week11_final_model_comparison.csv` | Final model comparison results from Week 11. |

## 9. Research Notebooks

| Notebook | Purpose |
| --- | --- |
| `01_data_exploration.ipynb` | Initial dataset inspection and exploration. |
| `02_exploratory_analysis.ipynb` | Exploratory analysis of historical data and patterns. |
| `03_decision_tree.ipynb` | Decision tree forecasting experiments. |
| `04_ml_workflow.ipynb` | Development of the machine learning workflow. |
| `05_ml_experiments.ipynb` | Machine learning experimentation and comparison. |
| `06_recent_retail_experiments.ipynb` | Experiments using the newer retail datasets. |
| `07_business_analysis.ipynb` | Business performance analysis. |
| `08_recommendation_engine.ipynb` | Development of recommendation logic. |
| `09_recommendation_evaluation.ipynb` | Evaluation of generated recommendations. |
| `10_controlled_ai_experiment.ipynb` | Controlled experimentation with the AI approach. |

## 10. Local Installation and Setup

### Prerequisites

- Python 3
- Node.js and npm
- Git

### Clone the Repository

```bash
git clone https://github.com/BizInsight26/bizinsight.git
cd bizinsight
```

Run the following Python commands from the directory containing `requirements.txt`.

### Backend Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

On Windows, activate the virtual environment using `.venv\Scripts\activate`.

Start FastAPI using the application's ASGI entry point. For example, if the application is defined as `app` in `app/main.py`:

```bash
python -m uvicorn app.main:app --reload
```

### Frontend Setup

Open a separate terminal in the `frontend/` directory:

```bash
npm install
npm run dev
```

Open the local URL displayed in the terminal. Ensure the frontend API configuration points to the running backend.

### Run the Non-AI Baseline

From the Python project directory:

```bash
python3 src/baseline.py
```

## 11. Testing

Run the automated test suite from the Python project directory:

```bash
python -m pytest
```

The original baseline tests can also be executed separately:

```bash
python3 tests/test_baseline.py
```

Testing supports verification of forecasting logic, analytical components and system behavior. The initial baseline was additionally verified through manual calculations.

## 12. Academic Documentation

The `docs/` directory contains supporting university documentation, including:

- `schema.sql` — Database schema.
- `data_structure.md` — Dataset and data model documentation.
- `baseline_calculations.md` — Manual baseline forecasting calculations.

The initial baseline test log is available at `tests/Week2_Test_Log.csv`.

## 13. Project Status

BizInsight has progressed from initial data exploration and non-AI baseline development to machine learning experimentation, business analysis, recommendation evaluation and full-stack application integration.

The current implementation supports CSV-based business data processing, analytical insights, sales forecasting and recommendation generation through an interactive frontend.

## 14. Future Improvements

- Support additional dataset formats and business domains.
- Expand forecasting approaches and evaluation strategies.
- Improve recommendation personalization and explainability.
- Introduce persistent data storage and historical analysis tracking.
- Extend automated testing and production deployment capabilities.

## 15. Repository

[BizInsight on GitHub](https://github.com/BizInsight26/bizinsight)

Developed as an academic project for the Introduction to Artificial Intelligence course.

## Copyright and License

Copyright © 2026 Martina Gjorgjevska. All rights reserved.

BizInsight is proprietary software developed as part of
the Introduction to Artificial Intelligence course.

Unauthorized copying, modification, distribution,
reproduction, or use of this software, in whole or in
part, is prohibited without prior written permission
from the copyright holder, except as permitted by law.

Third-party libraries and datasets remain subject to
their respective licenses.