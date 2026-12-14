import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)


# =========================================================
# CODEMENTOR - MODEL TRAINING V2
# =========================================================

DATASET_FILE = "extracted_features.csv"
MODEL_FILE = "algorithm_classifier.pkl"


# =========================================================
# LOAD DATASET
# =========================================================

print("=" * 70)
print("CODEMENTOR - RANDOM FOREST TRAINING V2")
print("=" * 70)

print("\nLoading feature dataset...")

df = pd.read_csv(
    DATASET_FILE
)

print(
    f"Dataset shape: {df.shape}"
)


# =========================================================
# FEATURE COLUMNS
# =========================================================

FEATURE_COLUMNS = [

    "function_count",

    "for_loop_count",

    "while_loop_count",

    "if_count",

    "function_calls",

    "recursion",

    "list_usage",

    "dict_usage",

    "sorting_usage",

    "max_loop_depth",

    "indexing_usage",

    "range_usage",

    "append_usage",

    "string_method_usage",

    "set_usage",

    "membership_usage",

    "comparison_usage"
]


TARGET_COLUMN = "algorithm_category"


# =========================================================
# CHECK FEATURES
# =========================================================

print("\nChecking feature columns...")

missing_features = [
    column
    for column in FEATURE_COLUMNS
    if column not in df.columns
]


if missing_features:

    raise ValueError(
        "Missing feature columns: "
        + str(missing_features)
    )


print(
    f"{len(FEATURE_COLUMNS)} features found."
)


# =========================================================
# PREPARE X AND Y
# =========================================================

X = df[
    FEATURE_COLUMNS
]

y = df[
    TARGET_COLUMN
]


print(
    f"\nNumber of samples: {len(X)}"
)

print(
    f"Number of classes: {y.nunique()}"
)


# =========================================================
# TRAIN / TEST SPLIT
# =========================================================

X_train, X_test, y_train, y_test = train_test_split(

    X,

    y,

    test_size=0.20,

    random_state=42,

    stratify=y
)


print(
    f"\nTraining samples: {len(X_train)}"
)

print(
    f"Testing samples: {len(X_test)}"
)


# =========================================================
# RANDOM FOREST
# =========================================================

print("\nTraining Random Forest...")

model = RandomForestClassifier(

    n_estimators=200,

    max_depth=12,

    random_state=42,

    class_weight="balanced",

    n_jobs=-1
)


model.fit(
    X_train,
    y_train
)


# =========================================================
# PREDICTIONS
# =========================================================

y_pred = model.predict(
    X_test
)


# =========================================================
# ACCURACY
# =========================================================

accuracy = accuracy_score(
    y_test,
    y_pred
)


print("\n" + "=" * 70)

print(
    f"TEST ACCURACY: {accuracy * 100:.2f}%"
)

print("=" * 70)


# =========================================================
# CLASSIFICATION REPORT
# =========================================================

print("\nCLASSIFICATION REPORT")
print("-" * 70)

print(
    classification_report(
        y_test,
        y_pred,
        zero_division=0
    )
)


# =========================================================
# FEATURE IMPORTANCE
# =========================================================

print("\nFEATURE IMPORTANCE")
print("-" * 70)

importance_df = pd.DataFrame({

    "feature":
        FEATURE_COLUMNS,

    "importance":
        model.feature_importances_

})


importance_df = importance_df.sort_values(

    by="importance",

    ascending=False
)


for _, row in importance_df.iterrows():

    print(
        f"{row['feature']:25} : "
        f"{row['importance']:.4f}"
    )


# =========================================================
# CONFUSION MATRIX
# =========================================================

print("\nCONFUSION MATRIX")
print("-" * 70)

labels = sorted(
    y.unique()
)

cm = confusion_matrix(
    y_test,
    y_pred,
    labels=labels
)

print(
    pd.DataFrame(
        cm,
        index=labels,
        columns=labels
    )
)


# =========================================================
# SAVE MODEL
# =========================================================

joblib.dump(
    model,
    MODEL_FILE
)


print("\n" + "=" * 70)

print(
    f"Model saved successfully: {MODEL_FILE}"
)

print("=" * 70)