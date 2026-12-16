"""
OE3 - House Price Prediction: dataset inspection and correlation analysis.

Run from the project root, or adjust DATA_DIR to match your notebook location.
Expected CSV: datasets/raw/oe3_house_pricing/train.csv
"""
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


DATA_DIR = Path("datasets/raw/oe3_house_pricing")
DATA_FILE = DATA_DIR / "train.csv"

df = pd.read_csv(DATA_FILE)

selected_columns = [
    "SalePrice",
    "Gr Liv Area",
    "Overall Qual",
    "Lot Area",
    "Year Built",
    "Garage Area",
    "TotRms AbvGrd",
]
analysis_df = df[selected_columns].copy()

print("Dataset shape:", df.shape)
print("\nSelected data information:")
analysis_df.info()

print("\nDescriptive statistics:")
print(analysis_df.describe().T)

print("\nRows with missing Garage Area:")
missing_garage = analysis_df[analysis_df["Garage Area"].isna()]
print(missing_garage)
print("\nFull source records:")
print(df.loc[missing_garage.index].T)

# Scatterplot: living area vs sale price
plt.figure(figsize=(8, 5))
plt.scatter(
    analysis_df["Gr Liv Area"],
    analysis_df["SalePrice"],
    alpha=0.5,
)
plt.xlabel("Above Ground Living Area (sq. ft.)")
plt.ylabel("Sale Price ($)")
plt.title("Living Area vs House Sale Price")
plt.tight_layout()
plt.show()

# Pairwise correlation: Pandas uses pairwise complete observations by default.
pearson_matrix = analysis_df.corr(method="pearson")
spearman_matrix = analysis_df.corr(method="spearman")

print("\nPearson correlation with SalePrice:")
print(pearson_matrix["SalePrice"].sort_values(ascending=False))

print("\nSpearman correlation with SalePrice:")
print(spearman_matrix["SalePrice"].sort_values(ascending=False))

print("\nLiving Area vs SalePrice:")
print("Pearson:", analysis_df["Gr Liv Area"].corr(
    analysis_df["SalePrice"], method="pearson"
))
print("Spearman:", analysis_df["Gr Liv Area"].corr(
    analysis_df["SalePrice"], method="spearman"
))

# Pearson heatmap
plt.figure(figsize=(10, 7))
sns.heatmap(
    pearson_matrix,
    annot=True,
    cmap="coolwarm",
    fmt=".2f",
    linewidths=0.5,
)
plt.title("Pearson Correlation Heatmap")
plt.tight_layout()
plt.show()
