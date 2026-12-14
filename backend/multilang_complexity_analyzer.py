from multilang_feature_extractor import extract_multilang_features


# ============================================================
# CODEMENTOR - MULTI-LANGUAGE COMPLEXITY ANALYZER
# ============================================================

def build_result(complexity, reason, patterns, limitations=None):
    """
    Standardized complexity analysis response.
    """

    return {
        "time_complexity": complexity,
        "confidence": "Heuristic",
        "reason": reason,
        "detected_patterns": patterns,
        "limitations": limitations or [
            "Complexity is inferred from source structure, not execution."
        ]
    }


def analyze_multilang_complexity(code, language):
    """
    Estimate time complexity for Python, Java and C++.

    Analysis:
        1. Parse and validate source code.
        2. Extract structural features.
        3. Detect loops and maximum nesting depth.
        4. Detect sorting and recursion.
        5. Estimate complexity using heuristic rules.
    """

    # --------------------------------------------------------
    # 1. FEATURE EXTRACTION
    # --------------------------------------------------------

    try:
        result = extract_multilang_features(code, language)

    except (ValueError, TypeError) as exc:
        return {
            "success": False,
            "error": str(exc),
            "time_complexity": "O(unknown)"
        }

    if not result["success"]:
        return {
            "success": False,
            "language": result["language"],
            "error": "Syntax validation failed.",
            "syntax_errors": result["syntax_errors"],
            "time_complexity": "O(unknown)"
        }

    features = result["features"]

    # --------------------------------------------------------
    # 2. READ STRUCTURAL FEATURES
    # --------------------------------------------------------

    for_count = features["for_loop_count"]
    while_count = features["while_loop_count"]

    total_loops = for_count + while_count

    max_depth = features["max_loop_depth"]

    has_recursion = features["recursion"] == 1
    has_sorting = features["sorting_usage"] == 1

    detected_patterns = []

    if for_count:
        detected_patterns.append("for_loop")

    if while_count:
        detected_patterns.append("while_loop")

    if max_depth >= 2:
        detected_patterns.append("nested_loops")

    if has_sorting:
        detected_patterns.append("sorting")

    if has_recursion:
        detected_patterns.append("recursion")

    limitations = [
        "Loop bounds and input-size dependencies are not fully inferred.",
        "Runtime complexity is estimated from syntax-tree patterns.",
        "Library and user-defined function internals are not analyzed."
    ]

    # --------------------------------------------------------
    # 3. RECURSION
    # --------------------------------------------------------

    if has_recursion:

        return {
            "success": True,
            "language": result["language"],
            "analysis": build_result(
                "O(unknown)",
                (
                    "Recursive function detected. Its recurrence relation "
                    "and recursive input reduction cannot yet be established "
                    "reliably by this analyzer."
                ),
                detected_patterns,
                limitations
            ),
            "structural_features": features
        }

    # --------------------------------------------------------
    # 4. SORTING
    # --------------------------------------------------------

    # Standard sorting is assumed to be O(n log n).
    # A deeper nested loop may dominate this cost.

    if has_sorting and max_depth < 2:

        return {
            "success": True,
            "language": result["language"],
            "analysis": build_result(
                "O(n log n)",
                (
                    "A recognized sorting operation was detected. "
                    "The analyzer assumes a standard comparison-based "
                    "sorting implementation."
                ),
                detected_patterns,
                limitations
            ),
            "structural_features": features
        }

    # --------------------------------------------------------
    # 5. NO LOOPS OR RECURSION
    # --------------------------------------------------------

    if total_loops == 0:

        if has_sorting:
            complexity = "O(n log n)"
            reason = "A sorting operation was detected."

        else:
            complexity = "O(1)"
            reason = (
                "No loops or recursion were detected. The analyzer "
                "estimates constant time for the recognized structure, "
                "assuming no hidden input-dependent function operations."
            )

        return {
            "success": True,
            "language": result["language"],
            "analysis": build_result(
                complexity,
                reason,
                detected_patterns,
                limitations
            ),
            "structural_features": features
        }

    # --------------------------------------------------------
    # 6. NESTED LOOPS
    # --------------------------------------------------------

    if max_depth >= 2:

        complexity = f"O(n^{max_depth})"

        reason = (
            f"Maximum loop nesting depth is {max_depth}. "
            f"Assuming every nested loop iterates proportionally "
            f"to the input size, the estimated complexity is "
            f"O(n^{max_depth})."
        )

        return {
            "success": True,
            "language": result["language"],
            "analysis": build_result(
                complexity,
                reason,
                detected_patterns,
                limitations
            ),
            "structural_features": features
        }

    # --------------------------------------------------------
    # 7. SINGLE OR SEQUENTIAL LOOPS
    # --------------------------------------------------------

    return {
        "success": True,
        "language": result["language"],
        "analysis": build_result(
            "O(n)",
            (
                f"{total_loops} loop(s) detected with maximum nesting "
                "depth 1. Assuming each loop processes input-sized data, "
                "the estimated complexity is O(n). Sequential linear "
                "loops remain O(n), not O(n²)."
            ),
            detected_patterns,
            limitations
        ),
        "structural_features": features
    }


# ============================================================
# LOCAL TEST
# ============================================================

if __name__ == "__main__":

    code = """
def solve(arr):
    for i in range(len(arr)):
        for j in range(len(arr)):
            print(i, j)
"""

    result = analyze_multilang_complexity(code, "python")

    print("=" * 65)
    print("CODEMENTOR - MULTI-LANGUAGE COMPLEXITY ANALYZER")
    print("=" * 65)

    print("Success:", result["success"])

    if result["success"]:

        print("Language:", result["language"])
        print("Complexity:", result["analysis"]["time_complexity"])
        print("Confidence:", result["analysis"]["confidence"])
        print("Reason:", result["analysis"]["reason"])

        print(
            "Detected Patterns:",
            result["analysis"]["detected_patterns"]
        )

        print(
            "Limitations:",
            result["analysis"]["limitations"]
        )

    else:
        print("Error:", result.get("error"))

    print("=" * 65)