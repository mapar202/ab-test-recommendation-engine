# E-commerce A/B Testing: Personalized Recommendation Engine

![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)
![Status](https://img.shields.io/badge/Status-Completed-success.svg)

## 📌 Project Overview
This project simulates and analyzes an **A/B Test** for an e-commerce platform. The goal was to determine if replacing a standard "Similar Products" section with a **AI-driven Collaborative Filtering Recommendation Engine** increases user conversion rates (CTR).

## 🚀 Key Business Question
"Does the new recommendation engine significantly increase the conversion rate compared to the current system, and is the effect consistent across different devices?"

## 🛠️ Tech Stack
* **Language:** Python
* **Environment:** VS Code, Jupyter Notebook
* **Libraries:** `Pandas`, `NumPy`, `Statsmodels`, `Seaborn`, `Matplotlib`

## 📊 Methodology & Workflow

### 1. Experimental Design & Power Analysis
Before execution, a **Power Analysis** was conducted to ensure statistical validity.
* **Baseline Conversion:** 20%
* **MDE (Minimum Detectable Effect):** 5%
* **Significance Level ($\alpha$):** 0.05
* **Statistical Power:** 0.80
* **Result:** Required sample size of **~1,050 users per group**.

### 2. Exploratory Data Analysis (EDA)
* Data was cleaned and checked for missing values.
* Conversion rates were visualized using Seaborn bar plots.
* **Initial Observation:** Treatment group showed a visible uplift (~24% vs ~19%).

![Conversion Rate Analysis](images/conversion_chart.png)

### 3. Hypothesis Testing (Z-Test)
A two-sample **Z-test for proportions** was performed:
* **Z-statistic:** -2.69
* **P-value:** 0.0072
* **Conclusion:** Since $P < 0.05$, we **reject the Null Hypothesis**. The improvement is statistically significant.

### 4. Segmented Analysis (Deep Dive)
Analysis by device showed consistent performance:
* **Desktop:** Conversion increased from 19.5% to 24.6%.
* **Mobile:** Conversion increased from 19.2% to 23.7%.

![Conversion Rate Analysis](images/CTR_by_Groups_Device.png)

## 📈 Final Business Insights
1. **Successful Rollout:** The recommendation engine is ready for 100% traffic deployment.
2. **Device Optimization:** While successful on both, the engine performed slightly better on Desktop. Future UI/UX testing is recommended for the Mobile recommendation slider.

---
## 📂 Project Structure
```text
├── data/                   # Simulated A/B test data 
├── imagess/                # Charts and screenshots for documentation
├── scripts/                # Python scripts for data generation
├── notebooks/              # Main analysis notebook (step-by-step)
├── README.md               # Project documentation
└── requirements.txt        # Dependencies