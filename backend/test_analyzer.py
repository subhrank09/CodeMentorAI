from analyzer import analyze_code


# =========================================================
# CODEMENTOR - COMPLETE ANALYZER TEST
# =========================================================


# =========================================================
# TEST CASES
# =========================================================

test_cases = {

    # -----------------------------------------------------
    # Test 1 - O(1)
    # -----------------------------------------------------

    "O(1) - Constant": """
def get_first(arr):

    return arr[0]
""",

    # -----------------------------------------------------
    # Test 2 - O(n)
    # -----------------------------------------------------

    "O(n) - Linear": """
def find_max(arr):

    maximum = arr[0]

    for x in arr:

        if x > maximum:
            maximum = x

    return maximum
""",

    # -----------------------------------------------------
    # Test 3 - O(n²)
    # -----------------------------------------------------

    "O(n²) - Nested": """
def matrix_sum(matrix):

    total = 0

    for i in range(len(matrix)):

        for j in range(len(matrix[i])):

            total += matrix[i][j]

    return total
""",

    # -----------------------------------------------------
    # Test 4 - O(n)
    # Sequential loops
    # -----------------------------------------------------

    "O(n) - Sequential": """
def process(arr):

    total = 0

    for x in arr:

        total += x

    for x in arr:

        print(x)

    return total
"""
}


# =========================================================
# HEADER
# =========================================================

print("=" * 70)
print("CODEMENTOR - COMPLETE ANALYZER TEST")
print("=" * 70)


# =========================================================
# RUN ALL TEST CASES
# =========================================================

for test_name, code in test_cases.items():

    print("\n")
    print("-" * 70)

    print(
        f"TEST: {test_name}"
    )

    print("-" * 70)

    # -----------------------------------------------------
    # Analyze code
    # -----------------------------------------------------

    result = analyze_code(code)

    # -----------------------------------------------------
    # Algorithm category
    # -----------------------------------------------------

    print(
        f"Algorithm Category: "
        f"{result['algorithm_category']}"
    )

    # -----------------------------------------------------
    # Classification confidence
    # -----------------------------------------------------

    print(
        f"Confidence: "
        f"{result['classification_confidence']}%"
    )

    # -----------------------------------------------------
    # Confidence level
    # -----------------------------------------------------

    print(
        f"Confidence Level: "
        f"{result['confidence_level']}"
    )

    # -----------------------------------------------------
    # Complexity
    # -----------------------------------------------------

    print(
        f"Time Complexity: "
        f"{result['time_complexity']}"
    )

    # -----------------------------------------------------
    # Complexity reason
    # -----------------------------------------------------

    print(
        f"Reason: "
        f"{result['complexity_reason']}"
    )

    # -----------------------------------------------------
    # Structural features
    # -----------------------------------------------------

    print(
        f"Features: "
        f"{result['structural_features']}"
    )

    # -----------------------------------------------------
    # Detected issues
    # -----------------------------------------------------

    print(
        f"Issues: "
        f"{result['detected_issues']}"
    )


# =========================================================
# COMPLETE
# =========================================================

print("\n")
print("=" * 70)
print("ALL ANALYZER TESTS COMPLETED!")
print("=" * 70)