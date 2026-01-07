# Heart Disease Risk Analytics (GitHub Pages)

A **GitHub Pages–ready** analytics mini-site built from `data/Heart_Disease_Prediction.csv`.

## What You Get
- A static dashboard (`index.html`) suitable for GitHub Pages
- Pre-rendered EDA figures under `assets/figures/`
- A reproducible script to rebuild figures locally: `scripts/build_reports.py`

## Enable GitHub Pages
1. Push this repo to GitHub
2. Go to **Settings → Pages**
3. Under **Build and deployment**, choose:
   - **Source:** Deploy from a branch
   - **Branch:** `main`
   - **Folder:** `/ (root)`
4. Save, then open the Pages URL GitHub provides

## Rebuild Figures Locally
```bash
pip install -r requirements.txt
python scripts/build_reports.py
```

## Dataset
- File: `data/Heart_Disease_Prediction.csv`
- Target column detected in your file: `Heart Disease`

## Suggested Resume Bullets
- Built a GitHub Pages–deployed analytics dashboard summarizing clinical risk factors for heart disease using EDA and reproducible reporting scripts.
- Generated interpretable visualizations (target distribution, feature comparisons, correlation matrix) and packaged deliverables for stakeholder-friendly review.
- Structured the repository for extension into predictive modeling, explainability, and data-quality monitoring workflows.
