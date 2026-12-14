import pandas as pd

from feature_extractor import extract_features


# =========================================================
# CODEMENTOR - DATASET FEATURE EXTRACTION V2
# =========================================================

INPUT_FILE = "dataset.csv"
OUTPUT_FILE = "extracted_features.csv"


# =========================================================
# LOAD DATASET
# =========================================================

print("=" * 70)
print("CODEMENTOR - DATASET FEATURE EXTRACTION V2")
print("=" * 70)

print("\nLoading dataset...")

df = pd.read_csv(INPUT_FILE)

print(
    f"Dataset shape: {df.shape}"
)


# =========================================================
# EXTRACT FEATURES
# =========================================================

print("\nExtracting Tree-sitter features...")

feature_rows = []


for index, row in df.iterrows():

    code = row["code"]

    features = extract_features(code)

    feature_rows.append({

        "sample_id": row["sample_id"],

        "algorithm_category":
            row["algorithm_category"],

        "time_complexity":
            row["time_complexity"],

        **features
    })


# =========================================================
# CREATE FEATURE DATAFRAME
# =========================================================

features_df = pd.DataFrame(
    feature_rows
)


# =========================================================
# SAVE FEATURES
# =========================================================

features_df.to_csv(
    OUTPUT_FILE,
    index=False
)


# =========================================================
# INFORMATION
# =========================================================

print("\nFeature extraction completed.")

print(
    f"Output shape: {features_df.shape}"
)

print(
    f"Saved to: {OUTPUT_FILE}"
)


print("\nColumns:")

for column in features_df.columns:

    print(
        f"  - {column}"
    )


# =========================================================
# CLASS DISTRIBUTION
# =========================================================

print("\nAlgorithm class distribution:")

print(
    features_df[
        "algorithm_category"
    ].value_counts().sort_index()
)


# =========================================================
# COMPLETE
# =========================================================

print("\n" + "=" * 70)

print(
    "DATASET FEATURE EXTRACTION V2 SUCCESSFUL!"
)

print("=" * 70)