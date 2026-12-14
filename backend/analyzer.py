import code
import joblib
import pandas as pd

from feature_extractor import extract_features
from complexity_analyzer import analyze_complexity


# =========================================================
# CODEMENTOR - COMPLETE ANALYZER
# =========================================================

MODEL_FILE = "algorithm_classifier.pkl"


# =========================================================
# LOAD TRAINED MODEL
# =========================================================

model = joblib.load(MODEL_FILE)


# =========================================================
# MODEL FEATURE COLUMNS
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


# =========================================================
# ANALYZE CODE
# =========================================================

def is_extremum_array_scan(code):
    """Detect a running minimum or maximum over an indexed collection."""
    import ast

    try:
        tree = ast.parse(code)
    except SyntaxError:
        return False

    initializers = set()

    for node in ast.walk(tree):
        if isinstance(node, ast.Assign):
            if isinstance(node.value, ast.Subscript):
                for target in node.targets:
                    if isinstance(target, ast.Name):
                        initializers.add(target.id)

    for loop in ast.walk(tree):
        if not isinstance(loop, ast.For):
            continue

        if not isinstance(loop.target, ast.Name):
            continue

        loop_variable = loop.target.id

        for statement in ast.walk(loop):
            if not isinstance(statement, ast.If):
                continue

            compared = {
                node.id for node in ast.walk(statement.test)
                if isinstance(node, ast.Name)
            }

            for accumulator in initializers:
                if accumulator not in compared or loop_variable not in compared:
                    continue

                for child in ast.walk(statement):
                    if isinstance(child, ast.Assign):
                        if any(
                            isinstance(target, ast.Name)
                            and target.id == accumulator
                            for target in child.targets
                        ):
                            return True

    return False


def is_binary_search(code):
    """Detect iterative binary search using midpoint and interval updates."""
    import ast

    try:
        tree = ast.parse(code)
    except SyntaxError:
        return False

    for loop in ast.walk(tree):
        if not isinstance(loop, ast.While):
            continue

        # Find midpoint assignments such as:
        # mid = (left + right) // 2
        midpoint_vars = set()

        for node in ast.walk(loop):
            if not isinstance(node, ast.Assign):
                continue

            value = node.value

            if not isinstance(value, ast.BinOp):
                continue

            if not isinstance(value.op, (ast.FloorDiv, ast.Div)):
                continue

            if not isinstance(value.left, ast.BinOp):
                continue

            if not isinstance(value.left.op, ast.Add):
                continue

            if not isinstance(value.left.left, ast.Name):
                continue

            if not isinstance(value.left.right, ast.Name):
                continue

            if not isinstance(value.right, ast.Constant):
                continue

            if value.right.value != 2:
                continue

            for target in node.targets:
                if isinstance(target, ast.Name):
                    midpoint_vars.add(target.id)

        if not midpoint_vars:
            continue

        # Check whether the midpoint is used for array indexing.
        midpoint_indexing = any(
            isinstance(node, ast.Subscript)
            and isinstance(node.slice, ast.Name)
            and node.slice.id in midpoint_vars
            for node in ast.walk(loop)
        )

        if not midpoint_indexing:
            continue

        # Check for interval updates using mid +/- 1.
        interval_updates = set()

        for node in ast.walk(loop):
            if not isinstance(node, ast.Assign):
                continue

            value = node.value

            if not isinstance(value, ast.BinOp):
                continue

            if not isinstance(value.left, ast.Name):
                continue

            if value.left.id not in midpoint_vars:
                continue

            if not isinstance(value.right, ast.Constant):
                continue

            if value.right.value != 1:
                continue

            if not isinstance(value.op, (ast.Add, ast.Sub)):
                continue

            for target in node.targets:
                if isinstance(target, ast.Name):
                    interval_updates.add(target.id)

        if len(interval_updates) >= 2:
            return True

    return False


def analyze_code(code):
    """
    Perform complete CodeMentor analysis.

    Pipeline:
        Source Code
            ↓
        Feature Extraction
            ↓
        ML Classification
            ↓
        Complexity Analysis
            ↓
        Basic Issue Detection
            ↓
        Final Analysis Report
    """

    # =====================================================
    # 1. FEATURE EXTRACTION
    # =====================================================

    features = extract_features(code)

    # =====================================================
    # 2. PREPARE MODEL INPUT
    # =====================================================

    model_input = pd.DataFrame(
        [
            [
                features[column]
                for column in FEATURE_COLUMNS
            ]
        ],
        columns=FEATURE_COLUMNS
    )

    # =====================================================
    # 3. ML CLASSIFICATION
    # =====================================================

    predicted_category = model.predict(model_input)[0]

    probabilities = model.predict_proba(model_input)[0]
    model_confidence = max(probabilities) * 100
    raw_model_prediction = str(predicted_category)

    binary_search_rule = is_binary_search(code)
    extremum_rule = is_extremum_array_scan(code)

    rule_override = binary_search_rule or extremum_rule

    if binary_search_rule:
        predicted_category = "Searching"
    elif extremum_rule:
        predicted_category = "Array"

    confidence = None if rule_override else model_confidence
    # =====================================================
    # 4. CONFIDENCE LEVEL
    # =====================================================

    if rule_override:
        confidence_level = "Rule-based"
    elif confidence >= 80:
        confidence_level = "High"
    elif confidence >= 50:
        confidence_level = "Moderate"
    else:
        confidence_level = "Low"

    # =====================================================
    # 5. COMPLEXITY ANALYSIS
    # =====================================================
    complexity = analyze_complexity(code)
    if binary_search_rule:
        complexity["time_complexity"] = "O(log n)"
        complexity["reason"] = (
            "Binary search pattern detected using midpoint calculation, "
            "array indexing and search interval updates. "
            "The search space is approximately halved in each iteration."
    )

    # =====================================================
    # 6. BASIC CODE ISSUE DETECTION
    # =====================================================

    issues = []

    # -----------------------------------------------------
    # Nested loops
    # -----------------------------------------------------

    if features["max_loop_depth"] >= 2:

        issues.append(
            "Nested loops detected. "
            "Check whether all loops are necessary."
        )

    # -----------------------------------------------------
    # Multiple conditionals
    # -----------------------------------------------------

    if features["if_count"] >= 3:

        issues.append(
            "Multiple conditional statements detected. "
            "Consider whether the logic can be simplified."
        )

    # -----------------------------------------------------
    # Many function calls
    # -----------------------------------------------------

    if features["function_calls"] >= 5:

        issues.append(
            "Several function calls were detected. "
            "Review repeated operations for possible optimization."
        )

    # -----------------------------------------------------
    # Recursion
    # -----------------------------------------------------

    if features["recursion"] == 1:

        issues.append(
            "Recursive function detected. "
            "Check the base case and recursive growth."
        )

    # =====================================================
    # 7. FINAL ANALYSIS REPORT
    # =====================================================

    report = {

        "algorithm_category": predicted_category,

        "classification_method": (
            "AST structural rule + Random Forest"
            if rule_override else "Random Forest (ML)"
        ),

        "raw_model_prediction": raw_model_prediction,
        "model_confidence": round(model_confidence, 2),

        "classification_confidence": (
            round(confidence, 2) if confidence is not None else None
        ),

        "confidence_level": confidence_level,

        "time_complexity": complexity[
            "time_complexity"
        ],

        "complexity_reason": complexity[
            "reason"
        ],

        "structural_features": features,

        "detected_issues": issues
    }

    return report


# =========================================================
# LOCAL TEST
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

    report = analyze_code(code)

    print("=" * 70)
    print("CODEMENTOR - COMPLETE ANALYSIS REPORT")
    print("=" * 70)

    # -----------------------------------------------------
    # Algorithm
    # -----------------------------------------------------

    print("\nALGORITHM CATEGORY")
    print("------------------")

    print(
        report["algorithm_category"]
    )

    # -----------------------------------------------------
    # Confidence
    # -----------------------------------------------------

    print("\nCLASSIFICATION CONFIDENCE")
    print("-------------------------")

    print(
        f"{report['classification_confidence']}%"
    )

    print(
        f"Confidence Level: "
        f"{report['confidence_level']}"
    )

    # -----------------------------------------------------
    # Complexity
    # -----------------------------------------------------

    print("\nTIME COMPLEXITY")
    print("---------------")

    print(
        report["time_complexity"]
    )

    # -----------------------------------------------------
    # Complexity reason
    # -----------------------------------------------------

    print("\nCOMPLEXITY REASON")
    print("-----------------")

    print(
        report["complexity_reason"]
    )

    # -----------------------------------------------------
    # Structural features
    # -----------------------------------------------------

    print("\nSTRUCTURAL FEATURES")
    print("-------------------")

    for feature, value in report[
        "structural_features"
    ].items():

        print(
            f"{feature:20} : {value}"
        )

    # -----------------------------------------------------
    # Detected issues
    # -----------------------------------------------------

    print("\nDETECTED ISSUES")
    print("----------------")

    if report["detected_issues"]:

        for issue in report[
            "detected_issues"
        ]:

            print(f"- {issue}")

    else:

        print(
            "No basic issues detected."
        )

    print("\n" + "=" * 70)
    print("COMPLETE ANALYSIS SUCCESSFUL!")
    print("=" * 70)