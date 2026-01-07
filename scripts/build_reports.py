import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
CSV = BASE / "data" / "Heart_Disease_Prediction.csv"
FIG_DIR = BASE / "assets" / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(CSV)
target = 'Heart Disease'

def save_fig(path):
    plt.tight_layout()
    plt.savefig(path, dpi=180, bbox_inches="tight")
    plt.close()

# Target distribution
plt.figure(figsize=(5.5,4))
counts = df[target].value_counts().sort_index()
plt.bar([str(i) for i in counts.index], counts.values)
plt.xlabel(f"{target} (Absence=0, Presence=1)")
plt.ylabel("Count")
plt.title("Target Distribution")
save_fig(FIG_DIR / "target_distribution.png")

# Age by target
age_col = next((c for c in df.columns if c.lower() == "age"), None)
if age_col:
    plt.figure(figsize=(6,4))
    for v in sorted(df[target].dropna().unique()):
        sub = df[df[target]==v][age_col].dropna()
        plt.hist(sub, bins=15, alpha=0.6, label=f"{target}={v}")
    plt.xlabel("Age")
    plt.ylabel("Frequency")
    plt.title("Age Distribution by Target")
    plt.legend()
    save_fig(FIG_DIR / "age_by_target.png")

# Cholesterol by target
chol_col = next((c for c in df.columns if c.lower() == "cholesterol"), None)
if chol_col:
    plt.figure(figsize=(5.5,4))
    data_by, labels = [], []
    for v in sorted(df[target].dropna().unique()):
        data_by.append(df[df[target]==v][chol_col].dropna())
        labels.append(str(v))
    plt.boxplot(data_by, labels=labels)
    plt.xlabel(target)
    plt.ylabel("Cholesterol")
    plt.title("Cholesterol by Target")
    save_fig(FIG_DIR / "cholesterol_by_target.png")

# Correlation matrix (numeric)
num_df = df.select_dtypes(include="number").copy()
if num_df.shape[1] >= 2:
    corr = num_df.corr(numeric_only=True)
    plt.figure(figsize=(8,6))
    plt.imshow(corr.values, aspect="auto")
    plt.xticks(range(len(corr.columns)), corr.columns, rotation=90, fontsize=7)
    plt.yticks(range(len(corr.index)), corr.index, fontsize=7)
    plt.title("Correlation Matrix (Numeric Features)")
    plt.colorbar()
    save_fig(FIG_DIR / "correlation_matrix.png")

print("Reports built successfully.")
