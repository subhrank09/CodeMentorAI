import joblib
import pandas as pd

from feature_extractor import extract_features
from complexity_analyzer import analyze_complexity


# =========================================================
# CODEMENTOR - CODE PREDICTION
# =========================================================

MODEL_FILE = "algorithm_classifier.pkl"


# ---------------------------------------------------------
# LOAD TRAINED MODEL
# ---------------------------------------------------------

model = joblib.load(MODEL_FILE)


# ---------------------------------------------------------
# FEATURE ORDER
# ---------------------------------------------------------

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
    "max_loop_depth"
]


# ---------------------------------------------------------
# PREDICT CODE
# ---------------------------------------------------------

def predict_code(code):

    # -----------------------------------------------------
    # FEATURE EXTRACTION
    # -----------------------------------------------------

    features = extract_features(code)

    # -----------------------------------------------------
    # CREATE DATAFRAME
    # -----------------------------------------------------

    model_input = pd.DataFrame(
        [[features[column] for column in FEATURE_COLUMNS]],
        columns=FEATURE_COLUMNS
    )

    # -----------------------------------------------------
    # ML PREDICTION
    # -----------------------------------------------------

    prediction = model.predict(model_input)[0]

    # -----------------------------------------------------
    # PREDICTION CONFIDENCE
    # -----------------------------------------------------

    probabilities = model.predict_proba(model_input)[0]

    confidence = max(probabilities) * 100

    # -----------------------------------------------------
    # COMPLEXITY ANALYSIS
    # -----------------------------------------------------

    complexity = analyze_complexity(code)

    # -----------------------------------------------------
    # RETURN RESULT
    # -----------------------------------------------------

    return {
        "algorithm_category": prediction,
        "confidence": confidence,
        "features": features,
        "complexity": complexity
    }


# =========================================================
# TEST
# =========================================================

if __name__ == "__main__":

    code = """
def find_max(arr):

    maximum = arr[0]

    for x in arr:

        if x > maximum:
            maximum = x

    return maximum
"""

    result = predict_code(code)

    print("=" * 70)
    print("CODEMENTOR - CODE ANALYSIS")
    print("=" * 70)

    print("\nSOURCE CODE:")
    print(code)

    # -----------------------------------------------------
    # CLASSIFICATION
    # -----------------------------------------------------

    print("\n" + "-" * 70)
    print("ALGORITHM CLASSIFICATION")
    print("-" * 70)

    print(
        f"Predicted Category : "
        f"{result['algorithm_category']}"
    )

    print(
        f"Confidence         : "
        f"{result['confidence']:.2f}%"
    )

    # -----------------------------------------------------
    # FEATURES
    # -----------------------------------------------------

    print("\n" + "-" * 70)
    print("STRUCTURAL FEATURES")
    print("-" * 70)

    for feature, value in result["features"].items():

        print(
            f"{feature:20} : {value}"
        )

    # -----------------------------------------------------
    # COMPLEXITY
    # -----------------------------------------------------

    print("\n" + "-" * 70)
    print("COMPLEXITY ANALYSIS")
    print("-" * 70)

    for key, value in result["complexity"].items():

        print(
            f"{key:22} : {value}"
        )

    print("\n" + "=" * 70)
    print("CODEMENTOR ANALYSIS COMPLETE!")
    print("=" * 70)