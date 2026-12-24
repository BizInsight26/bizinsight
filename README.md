# BizInsight

### AI-Powered Business Analytics and Decision Support Platform

**Analyze → Predict → Recommend**

BizInsight is an AI-powered business analytics and decision support application developed as part of the Introduction to Artificial Intelligence course at South East European University.

The platform enables small businesses to analyze historical performance, forecast future sales and identify actionable opportunities through data-driven recommendations. It combines traditional business analytics, machine learning and rule-based decision logic within an integrated web application.

## 1. Project Overview

Small businesses generate valuable operational data but often lack the analytical tools required to transform it into meaningful business insights.

BizInsight addresses this problem by providing an interactive platform where users can upload historical sales datasets, explore financial and operational performance, generate store-level sales forecasts and receive recommendations supported by analytical evidence.

The project follows a structured development process, progressing from data exploration and non-AI baseline development to machine learning experimentation, controlled evaluation, full-stack integration and final system testing.

## 2. Project Objectives

- Explore, clean and prepare real-world business datasets.
- Establish non-AI forecasting baselines.
- Develop and evaluate machine learning forecasting models.
- Identify business trends, seasonal patterns and performance indicators.
- Detect unusual sales behavior at business and store levels.
- Generate actionable recommendations supported by analytical evidence.
- Integrate analytical and AI components into an interactive web application.
- Evaluate forecasting accuracy and verify system functionality through controlled experiments and testing.

## 3. Main Features

| Feature | Description |
| --- | --- |
| Dataset Upload | Upload historical business data using CSV and Excel files. |
| Dataset Validation | Detect missing required attributes, invalid numerical values, invalid dates and empty datasets. |
| Business Overview | Display key financial indicators, business performance charts and prioritized recommendations. |
| Financial Analysis | Analyze net sales, gross profit, profit margins and monthly performance. |
| Product Analysis | Identify product performance and profitability opportunities. |
| Store Analysis | Evaluate individual store performance and historical sales trends. |
| Promotion Analysis | Assess discount effectiveness and promotional profitability. |
| Returns Analysis | Identify products with significant return rates. |
| Anomaly Detection | Detect unusual sales spikes and declines at business and store levels. |
| AI Sales Forecasting | Generate 7-day, 14-day and 30-day store-level forecasts using Random Forest. |
| Recommendation Engine | Generate actionable suggestions using analytical findings, predictions and business rules. |
| Supporting Data | Present structured numerical evidence behind recommendations. |
| Interactive Filtering | Filter analysis periods and search or filter recommendations. |
| Demonstration Mode | Explore application functionality using predefined business data. |

## 4. System Architecture

BizInsight follows a modular client-server architecture that separates presentation, application integration, analytical processing and machine learning components.

```mermaid
flowchart TD
    A[CSV / Excel Dataset] --> B[React and TypeScript Frontend]
    B <-->|REST API / JSON| C[FastAPI Backend]
    C --> D[Dataset Validation and Preprocessing]
    D --> E[Business Analysis]
    D --> F[Random Forest Forecasting]
    E --> G[Rule-Based Recommendation Engine]
    F --> G
    E --> H[Structured Analytical Results]
    F --> H
    G --> H
    H --> C
```

The frontend handles user interaction, dashboard visualization and presentation of analytical results.

The FastAPI backend processes incoming requests, validates uploaded datasets, executes Python analytical and machine learning components, and returns structured JSON responses.

The recommendation engine uses existing analytical calculations and forecasting outputs to generate business recommendations with supporting numerical metrics.

## 5. Technologies

| Area | Technologies |
| --- | --- |
| Frontend | React, TypeScript, Vite |
| Backend | Python, FastAPI, REST API |
| Data Processing | pandas, NumPy |
| Machine Learning | scikit-learn |
| Research and Experimentation | Jupyter Notebook |
| Data Visualization | Matplotlib, Seaborn |
| Backend Testing | pytest |
| Frontend Testing | Node.js Test Runner, tsx |
| Version Control | Git, GitHub |

## 6. Datasets

Multiple datasets were used throughout the project for research, model development, analytical validation and system testing.

### 6.1 Rossmann Store Sales

The initial real-world dataset contains historical retail sales, store information, promotions, holidays and competition-related attributes.

It was used for exploratory data analysis, preprocessing, feature engineering and initial forecasting experiments.

**Source:** [Rossmann Store Sales — Kaggle](https://www.kaggle.com/competitions/rossmann-store-sales/data)

### 6.2 Synthetic Sales Dataset

A custom synthetic dataset was created to validate the initial non-AI forecasting baseline under controlled conditions.

**File:** `data/synthetic_sales.csv`

The dataset supported manual calculations and verification of the initial forecasting logic.

### 6.3 Retail Sales and Inventory Datasets

More recent retail datasets were introduced to support detailed business analysis, forecasting, recommendation generation and controlled AI experimentation.

| Dataset | File |
| --- | --- |
| Retail Sales | `retail_sales_ml_apl.csv` |
| Retail Inventory | `retail_inventory_ml_apl.csv` |

The retail sales dataset contains 125,751 transactions covering 40 stores and 2,326 products between June 2025 and April 2026.

**Source:** [Retail Transactions and Stocks Data — Mendeley Data](https://data.mendeley.com/datasets/27x8mjm8k4/1)

**Author:** Jimmy Smith (2026)  
**License:** CC BY 4.0

### 6.4 Final Testing Datasets

Controlled synthetic datasets were created to evaluate system behavior under different business conditions.

| Dataset | Testing purpose |
| --- | --- |
| `stable_sales.csv` | Stable business performance |
| `growth_decline_sales.csv` | Growing, declining and stable store trends |
| `seasonal_anomalies_sales.csv` | Seasonal patterns and unusual sales behavior |
| `missing_required_column.csv` | Missing mandatory dataset attributes |
| `invalid_numeric_values.csv` | Invalid numerical data |
| `invalid_dates.csv` | Invalid date values |
| `insufficient_history.csv` | Insufficient historical forecasting data |
| `empty_dataset.csv` | Empty file validation |

**Location:** `data/testing/`

### 6.5 Data Preparation

The data preparation workflow includes dataset validation, data type conversion, date processing, missing-value handling, historical aggregation and feature engineering.

Uploaded datasets must satisfy the application's required data structure. A sample dataset and file requirements are available through the Upload Dataset page.

## 7. Artificial Intelligence and Analytical Workflow

### 7.1 Non-AI Baselines

The initial non-AI baseline predicts next-day sales using average historical sales for each store.

The final controlled experiment additionally evaluates two forecasting baselines:

- Seven-day Rolling Average
- Seasonal Naive forecasting

These approaches provide reference points for evaluating the added value of machine learning.

### 7.2 Machine Learning Forecasting

The project investigates Decision Tree and Random Forest regression models.

The final application uses Random Forest to generate store-level sales forecasts for the following prediction horizons:

- Next 7 days
- Next 14 days
- Next 30 days

The model uses calendar-based features and historical sales features, including lagged sales, rolling averages and recent sales trends.

Forecasting begins after the selected store's last recorded sales date. Uploaded datasets require at least 90 recorded sales days and sufficient usable training observations.

Multi-day forecasts are generated recursively using previously predicted values where future historical observations are unavailable.

### 7.3 Business Analysis

The analytical component evaluates historical business performance across six areas:

- Financial performance
- Product performance
- Store performance
- Promotions
- Returns
- Sales anomalies

Store trend analysis compares recent historical sales periods to classify stores as growing, declining or stable.

Anomaly detection evaluates unusual sales behavior using recent comparable weekday observations at both business and store levels.

### 7.4 Recommendation Engine

The recommendation engine uses predefined business rules and calculated analytical metrics to identify opportunities and potential risks.

Historical recommendations address product profitability, declining sales, store performance, promotions, returns and sales anomalies.

Forecast-based recommendations identify expected sales growth, expected sales decline, high-sales opportunities and low-sales risks.

Recommendations include findings, suggested actions, priority classifications and structured supporting metrics where available.

The recommendation engine is rule-based rather than a generative AI system.

## 8. AI Model Evaluation

A controlled experiment was conducted using identical evaluation data and metrics to compare non-AI forecasting baselines against machine learning approaches.

### 8.1 One-Step Forecasting Results

| Forecasting method | MAE | RMSE |
| --- | ---: | ---: |
| Random Forest — Full Features | 370.80 | 512.04 |
| Rolling Average | 388.59 | 531.30 |
| Random Forest — Calendar Features | 396.42 | 557.53 |
| Seasonal Naive | 443.92 | 648.67 |
| Decision Tree | 565.45 | 893.48 |

The full-feature Random Forest model achieved a 4.58% reduction in MAE and a 3.63% reduction in RMSE compared with the Rolling Average baseline.

### 8.2 Multi-Step Forecasting Results

| Forecast horizon | Random Forest MAE | Rolling Average MAE |
| --- | ---: | ---: |
| 7 days | 427.42 | 445.38 |
| 14 days | 444.27 | 450.60 |
| 30 days | 458.90 | 447.57 |

The results demonstrate that Random Forest improves forecasting accuracy under certain conditions but does not consistently outperform traditional forecasting approaches over longer prediction horizons.

### 8.3 Experimental Reproducibility

The controlled experiment implementation is available in:

`notebooks/10_controlled_ai_experiment.ipynb`

Experimental datasets, model logs, raw predictions and comparison results are stored in:

`results/experiments/`

## 9. Project Structure

The combined project workspace follows the structure below:

```text
BizInsight/
├── bizinsight/
│   ├── app/
│   ├── data/
│   │   ├── raw/
│   │   ├── processed/
│   │   ├── recent_retail/
│   │   └── testing/
│   ├── docs/
│   ├── models/
│   ├── notebooks/
│   ├── results/
│   │   ├── business_analysis/
│   │   ├── evaluation/
│   │   ├── experiments/
│   │   └── recommendations/
│   ├── src/
│   ├── tests/
│   ├── requirements.txt
│   └── README.md
└── frontend/
    ├── src/
    ├── tests/
    ├── package.json
    └── vite.config.ts
```

### Directory Descriptions

| Directory | Purpose |
| --- | --- |
| `bizinsight/app/` | FastAPI application and integration layer |
| `bizinsight/data/` | Research, demonstration and testing datasets |
| `bizinsight/docs/` | Supporting academic and technical documentation |
| `bizinsight/models/` | Machine learning model artifacts |
| `bizinsight/notebooks/` | Research and experimental notebooks |
| `bizinsight/results/` | Analytical and experimental outputs |
| `bizinsight/src/` | Core analytical, forecasting and recommendation logic |
| `bizinsight/tests/` | Backend automated tests and testing evidence |
| `frontend/src/` | User interface, visualization and API integration |
| `frontend/tests/` | Frontend automated tests |

Local generated directories such as `.venv/`, `node_modules/`, `dist/` and `.pytest_cache/` are omitted.

## 10. Local Installation and Setup

### 10.1 Prerequisites

The following software is required to install and run BizInsight:

| Software | Tested version |
| --- | --- |
| Python | 3.14.5 |
| Node.js | 26.0.0 |
| npm | 11.12.1 |
| Git | Required for repository cloning |

The application was developed and tested in a macOS environment.

Backend dependencies are specified in `requirements.txt`, while frontend dependencies are defined in `package.json`.

Using the tested runtime versions is recommended to ensure compatibility and reproducibility.

### 10.2 Obtain the Source Code

BizInsight is organized into two separate GitHub repositories containing the backend and frontend implementations.

Create a project directory and clone both repositories:

```bash
mkdir BizInsight
cd BizInsight

git clone https://github.com/BizInsight26/bizinsight.git
git clone https://github.com/BizInsight26/frontend.git
```

The resulting project structure should be:

```text
BizInsight/
├── bizinsight/
└── frontend/
```

Alternatively, extract the complete academic submission archive containing both application directories.

Access to both repositories or the complete submission archive is required to run the application.
### 10.3 Backend Installation

Open a terminal in the backend directory containing `requirements.txt` and `app/`.

Create a Python virtual environment:

```bash
python3 -m venv .venv
```

Activate the virtual environment.

**macOS / Linux:**

```bash
source .venv/bin/activate
```

**Windows PowerShell:**

```powershell
.\.venv\Scripts\Activate.ps1
```

Install the required Python dependencies:

```bash
python -m pip install -r requirements.txt
```

Start the FastAPI backend:

```bash
python -m uvicorn app.main:app --reload
```

The default backend address is:

```text
http://127.0.0.1:8000
```

FastAPI interactive API documentation is normally available at:

```text
http://127.0.0.1:8000/docs
```

Keep the backend terminal running while using the application.

### 10.4 Frontend Installation

Open a separate terminal from the project root and navigate to the frontend directory:

```bash
cd frontend
```

Install the frontend dependencies using the committed dependency lockfile:

```bash
npm ci
```

Start the frontend development server:

```bash
npm run dev
```

The frontend is accessible at:

http://localhost:3000

#### API Configuration

By default, the frontend communicates with the backend at:

http://localhost:8000

No additional environment configuration is required for the default local setup.

If a different backend address is required, create a `.env.local` file in the frontend directory containing:

```env
VITE_API_URL=http://localhost:8000
```

Restart the frontend development server after modifying environment variables.

The backend CORS configuration permits requests from the following frontend origins:

- http://localhost:3000
- http://localhost:5173

Both the backend and frontend servers must remain running while using the application's analytical and forecasting functionality.

### 10.5 Running the Application

After starting both servers:

1. Open the frontend application in a web browser.
2. Explore the demonstration dashboard or upload a compatible dataset.
3. Navigate to Business Analysis to explore historical performance.
4. Open Sales Forecasting and select a store and prediction horizon.
5. Generate a sales forecast.
6. Navigate to Recommendations to review suggested business actions and supporting data.

For an initial demonstration, use one of the synthetic datasets provided in `bizinsight/data/testing/`.

### 10.6 Troubleshooting

| Issue | Suggested solution |
| --- | --- |
| Backend connection failure | Verify that FastAPI is running at `http://localhost:8000` and check the `/health` endpoint. |
| Missing Python dependencies | Activate the virtual environment and reinstall `requirements.txt`. |
| Missing frontend dependencies | Run `npm ci` from the frontend directory. |
| Incorrect API address | Verify the optional `VITE_API_URL` environment variable and restart the frontend server. |
| CORS error | Access the frontend through `http://localhost:3000` and verify the backend's allowed origins. |
| Invalid dataset | Review the validation message and required dataset attributes. |
| Forecast unavailable | Verify that the selected store contains sufficient historical sales data. |
| Missing pretrained model artifacts | Ensure the required model files are available in the backend `models/` directory. |
| Port already in use | Stop the conflicting process or configure an alternative port and update the corresponding API and CORS settings. |

### 10.7 Required Datasets and Model Artifacts

The backend repository includes the synthetic datasets required for functional testing in the `data/testing/` directory.

Uploaded-dataset forecasting dynamically trains a Random Forest model using the historical sales data provided by the user. No manual model training is required before using this functionality.

The pretrained forecasting endpoint uses the following artifacts included in the `models/` directory:

- `advanced_features_2026.pkl`
- `advanced_random_forest_2026.pkl`
- `historical_sales_2026.pkl`

These artifacts are included in the repository to support reproducibility.

Larger experimental model artifacts and certain research datasets are excluded from version control to reduce repository size. They can be regenerated using the corresponding research notebooks and original datasets.

No additional model downloads are required for the core application workflows.

## 11. Research Notebooks

| Notebook | Purpose |
| --- | --- |
| `01_data_exploration.ipynb` | Initial dataset inspection |
| `02_exploratory_analysis.ipynb` | Exploratory data analysis |
| `03_decision_tree.ipynb` | Decision Tree forecasting |
| `04_ml_workflow.ipynb` | Machine learning workflow development |
| `05_ml_experiments.ipynb` | Model experimentation and comparison |
| `06_recent_retail_experiments.ipynb` | Recent retail dataset experiments |
| `07_business_analysis.ipynb` | Business performance analysis |
| `08_recommendation_engine.ipynb` | Recommendation engine development |
| `09_recommendation_evaluation.ipynb` | Recommendation evaluation |
| `10_controlled_ai_experiment.ipynb` | Controlled AI-versus-baseline experiment |

## 12. Testing and Verification

BizInsight was evaluated through automated regression testing, controlled synthetic datasets, real-world retail data, manual functional testing and defect correction.

### 12.1 Backend Testing

From the backend directory, with the virtual environment activated, run:

```bash
python -m pytest -v
```

### 12.2 Frontend Testing

From the frontend directory, run:

```bash
npm test
```

### 12.3 TypeScript Verification

From the frontend directory, run:

```bash
npm run lint
```

This command executes `tsc --noEmit` to verify TypeScript correctness without generating compiled files.

### 12.4 Production Build

```bash
npm run build
```

The production-ready frontend files are generated in the `dist/` directory.

### 12.5 Final Automated Test Results

| Verification | Result |
| --- | --- |
| Backend automated tests | 35/35 passed |
| Frontend automated tests | 17/17 passed |
| Total automated tests | 52/52 passed |
| Automated test pass rate | 100% |
| TypeScript compilation | Passed |
| Production build | Passed |

The final regression verification was completed on December 24, 2026.

No automated test failures or blocking production build errors occurred in the final verification.

### Final Installation and Integration Verification

A fresh installation from both GitHub repositories was successfully
verified on December 24, 2026. Backend health, frontend connectivity,
and analysis of a 19,669-record synthetic dataset were confirmed.

Two additional integration defects involving incomplete financial
reporting periods and backend availability feedback were corrected
and successfully retested.

The npm dependency audit identified unresolved high-severity
SheetJS (xlsx) security advisories. Remediation is required before
public production deployment.

See [Final Test and Verification Log](tests/Final_Test_Log.md)
for detailed results and limitations.

### 12.6 Manual Testing

Manual testing covered:

- Stable, growing and declining business conditions.
- Seasonal sales patterns and anomaly detection.
- Invalid dataset handling.
- Analysis period filtering.
- Cross-page KPI consistency.
- Recommendation search and filtering.
- Recommendation supporting data.
- Recommendation resolution and active-count synchronization.
- Forecast horizon and store selection.
- Forecast recalculation after dataset switching.
- Backend connection failure during dataset upload.

Testing evidence and screenshots are organized within the project's testing directories.

### 12.7 Defect Correction

| Defect | Correction |
| --- | --- |
| Missing historical store trend detection | Implemented historical store trend classification and decline recommendations. |
| Missing store-level sales anomaly detection | Extended anomaly detection to business and individual store levels. |
| Missing supporting data for uploaded recommendations | Implemented structured supporting metrics across the backend and frontend. |

All three defects were corrected and successfully retested within the evaluated scenarios.

## 13. Academic Documentation

Supporting documentation is maintained in the `docs/` directory and accompanying academic submission files.

The documentation includes dataset descriptions, analytical methodology, experimental results, testing evidence, identified defects, system limitations and AI-use disclosure.

Existing supporting files include:

- `schema.sql` — Database schema documentation.
- `data_structure.md` — Dataset and data model documentation.
- `baseline_calculations.md` — Manual baseline calculations.

The initial baseline test log is available at `tests/Week2_Test_Log.csv`.

## 14. Limitations

BizInsight is an academic prototype rather than a production-ready commercial system.

The following limitations should be considered when interpreting its results:

- Forecasting accuracy depends on the quality and availability of historical sales data.
- Random Forest does not consistently outperform traditional baselines across all stores and forecasting horizons.
- Recursive forecasting may accumulate prediction errors over longer horizons.
- External factors such as weather, market conditions and unexpected business events are not comprehensively modeled.
- Anomaly detection may generate substantial alert volumes on highly variable datasets.
- Forecasts do not currently provide prediction intervals.
- Recommendations require human interpretation and verification.
- Real-world financial improvements resulting from recommendations have not been experimentally established.
- Persistent data storage, production deployment and advanced security mechanisms are outside the current prototype scope.

## 15. Privacy, Ethics and Human Oversight

BizInsight processes business datasets to support analytical decision-making. Users should avoid uploading confidential or personally identifiable information unless appropriate safeguards are in place.

Forecasts and recommendations are intended to support human decision-making rather than replace it.

Business owners remain responsible for evaluating suggested actions, verifying analytical findings and considering relevant operational circumstances before making decisions.

## 16. Future Improvements

- Extend forecasting approaches and model evaluation.
- Introduce uncertainty estimation and prediction intervals.
- Improve anomaly prioritization and reduce excessive alerts.
- Incorporate relevant external forecasting variables.
- Introduce persistent storage and historical analysis tracking.
- Expand recommendation personalization.
- Improve frontend performance through code splitting.
- Introduce production-level security and deployment capabilities.

## 17. Project Status

BizInsight has reached the functional academic prototype stage.

The application integrates historical business analysis, machine learning forecasting, rule-based recommendations, dataset validation and interactive visualization within a single full-stack system.

The implementation has been evaluated through controlled AI experiments, synthetic testing scenarios, manual functional testing and automated regression testing.

## 18. Academic Information

| | |
| --- | --- |
| Project | BizInsight |
| Student | Martina Gjorgjevska |
| Student ID | 131764 |
| University | South East European University |
| Course | Introduction to Artificial Intelligence |
| Professor | Azir Aliu |
| Year | 2026 |

## 19. Source Code Repositories

The BizInsight source code is organized into two repositories maintained under the BizInsight26 GitHub organization.

| Repository | Description |
| --- | --- |
| [BizInsight Backend](https://github.com/BizInsight26/bizinsight) | Python backend, FastAPI endpoints, analytical algorithms, machine learning models, research notebooks and automated tests. |
| [BizInsight Frontend](https://github.com/BizInsight26/frontend) | React and TypeScript application, interactive dashboards, data visualization, API integration and frontend tests. |

Both repositories are required to reproduce the complete application.

Developed as an academic project for the Introduction to Artificial Intelligence course at South East European University.

## Copyright and License

Copyright © 2026 Martina Gjorgjevska. All rights reserved.

BizInsight is proprietary software developed as part of the Introduction to Artificial Intelligence course.

Unauthorized copying, modification, distribution, reproduction or use of this software, in whole or in part, is prohibited without prior written permission from the copyright holder, except as permitted by law.

Third-party libraries and datasets remain subject to their respective licenses.