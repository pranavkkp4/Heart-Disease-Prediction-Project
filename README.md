# Heart Disease Risk Analytics (GitHub Pages)

This repository contains a **GitHub Pages–deployed data analytics project** that explores clinical and lifestyle risk factors associated with heart disease. The project emphasizes **exploratory data analysis (EDA), reproducible reporting, and analytics-ready project structure**, mirroring real-world data analytics workflows.

---

## Project Overview

The goal of this project is to analyze a structured clinical dataset and surface **data-driven insights** related to cardiovascular risk. The repository is designed to be:

* **Immediately viewable** via GitHub Pages
* **Reproducible** using Python scripts
* **Extensible** into predictive modeling, explainability, and data quality monitoring

This makes it suitable for **internship and entry-level data analytics roles**, particularly in healthcare, finance, or applied analytics contexts.

---

## Technologies Used

* **Python** — data manipulation and analysis
* **Pandas** — data cleaning and feature exploration
* **Matplotlib** — static data visualization for reporting
* **HTML / CSS / JavaScript** — lightweight frontend for GitHub Pages
* **GitHub Pages** — hosting and deployment of analytics artifacts
* **Git / GitHub** — version control and reproducibility

---

## Key Features

* **Static Analytics Dashboard**

  * Hosted via GitHub Pages using `index.html`
  * Displays key dataset metrics and EDA visualizations

* **Exploratory Data Analysis**

  * Target distribution analysis
  * Feature comparisons (e.g., age, cholesterol vs. disease outcome)
  * Numeric correlation matrix

* **Reproducible Reporting**

  * All figures are generated programmatically
  * A single script (`scripts/build_reports.py`) rebuilds all visual artifacts

* **Analytics-First Project Structure**

  * Clear separation of data, scripts, assets, and reports
  * Designed for easy extension into machine learning pipelines

---

## Repository Structure

```
├── index.html              # GitHub Pages dashboard
├── assets/
│   ├── figures/            # Pre-rendered EDA charts
│   ├── css/                # Styling for the dashboard
│   └── js/                 # Optional frontend logic
├── data/
│   └── Heart_Disease_Prediction.csv
├── scripts/
│   └── build_reports.py    # Reproducible EDA generation
├── reports/
│   └── summary.md          # Dataset and analysis summary
├── requirements.txt
└── README.md
```

---

## Dataset

* **Source file:** `data/Heart_Disease_Prediction.csv`
* **Target variable:** `Heart Disease`

  * `Presence` → heart disease present
  * `Absence` → no heart disease

The dataset contains demographic, clinical, and exercise-related attributes commonly used in cardiovascular risk assessment.

---

## Running the Project Locally

To regenerate all figures:

```bash
pip install -r requirements.txt
python scripts/build_reports.py
```

All visual outputs will be saved to `assets/figures/`.

---

## GitHub Pages Deployment

To enable the live dashboard:

1. Push this repository to GitHub
2. Navigate to **Settings → Pages**
3. Under **Build and deployment**:

   * Source: **Deploy from a branch**
   * Branch: **main**
   * Folder: **/ (root)**
4. Save and open the generated Pages URL

---

## Why This Project Is Useful

This project demonstrates:

* Practical **data analytics skills** (EDA, visualization, interpretation)
* **Reproducible workflows** used in professional analytics teams
* Familiarity with **data-driven decision support**
* Ability to present results in a **stakeholder-friendly format**

It also provides a strong foundation for future enhancements such as predictive modeling, explainability (e.g., SHAP), and analytics engineering workflows.
