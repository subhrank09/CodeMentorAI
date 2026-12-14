from multilang_feature_extractor import extract_multilang_features


TEST_CASES = [

    # --------------------------------------------------
    # 1. NESTED LOOPS
    # --------------------------------------------------

    {
        "name": "Python Nested Loops",
        "language": "python",
        "code": """
def solve(arr):
    for i in range(len(arr)):
        for j in range(len(arr)):
            print(i, j)
""",
        "expected": {
            "for_loop_count": 2,
            "max_loop_depth": 2,
        },
    },

    {
        "name": "Java Nested Loops",
        "language": "java",
        "code": """
public class Main {
    public static void solve(int[] arr) {
        for (int i = 0; i < arr.length; i++) {
            for (int j = 0; j < arr.length; j++) {
                System.out.println(i + j);
            }
        }
    }
}
""",
        "expected": {
            "for_loop_count": 2,
            "max_loop_depth": 2,
        },
    },

    {
        "name": "C++ Nested Loops",
        "language": "cpp",
        "code": """
#include <iostream>
using namespace std;

void solve(int n) {
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n; j++) {
            cout << i + j;
        }
    }
}
""",
        "expected": {
            "for_loop_count": 2,
            "max_loop_depth": 2,
        },
    },

    # --------------------------------------------------
    # 2. WHILE LOOPS
    # --------------------------------------------------

    {
        "name": "Python While Loop",
        "language": "python",
        "code": """
def solve(n):
    while n > 0:
        n -= 1
""",
        "expected": {
            "while_loop_count": 1,
        },
    },

    {
        "name": "Java While Loop",
        "language": "java",
        "code": """
public class Main {
    public static void solve(int n) {
        while (n > 0) {
            n--;
        }
    }
}
""",
        "expected": {
            "while_loop_count": 1,
        },
    },

    {
        "name": "C++ While Loop",
        "language": "cpp",
        "code": """
void solve(int n) {
    while (n > 0) {
        n--;
    }
}
""",
        "expected": {
            "while_loop_count": 1,
        },
    },

    # --------------------------------------------------
    # 3. RECURSION
    # --------------------------------------------------

    {
        "name": "Python Recursion",
        "language": "python",
        "code": """
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)
""",
        "expected": {
            "recursion": 1,
        },
    },

    {
        "name": "Java Recursion",
        "language": "java",
        "code": """
public class Main {
    public static int factorial(int n) {
        if (n <= 1) {
            return 1;
        }
        return n * factorial(n - 1);
    }
}
""",
        "expected": {
            "recursion": 1,
        },
    },

    {
        "name": "C++ Recursion",
        "language": "cpp",
        "code": """
int factorial(int n) {
    if (n <= 1) {
        return 1;
    }
    return n * factorial(n - 1);
}
""",
        "expected": {
            "recursion": 1,
        },
    },

    # --------------------------------------------------
    # 4. SORTING
    # --------------------------------------------------

    {
        "name": "Python Sorting",
        "language": "python",
        "code": """
def sort_array(arr):
    arr.sort()
    return arr
""",
        "expected": {
            "sorting_usage": 1,
        },
    },

    {
        "name": "Java Sorting",
        "language": "java",
        "code": """
import java.util.Arrays;

public class Main {
    public static void sortArray(int[] arr) {
        Arrays.sort(arr);
    }
}
""",
        "expected": {
            "sorting_usage": 1,
        },
    },

    {
        "name": "C++ Sorting",
        "language": "cpp",
        "code": """
#include <algorithm>
#include <vector>
using namespace std;

void sortArray(vector<int>& arr) {
    sort(arr.begin(), arr.end());
}
""",
        "expected": {
            "sorting_usage": 1,
        },
    },
]


def run_tests():

    passed = 0
    failed = 0

    print("=" * 75)
    print("CODEMENTOR - MULTILINGUAL FEATURE EXTRACTION TEST SUITE")
    print("=" * 75)

    for test in TEST_CASES:

        result = extract_multilang_features(
            test["code"],
            test["language"]
        )

        test_passed = True

        if not result["success"]:
            test_passed = False
            print("\nSYNTAX ERROR:", test["name"])
            print(result["syntax_errors"])

        else:
            features = result["features"]

            for feature, expected_value in test["expected"].items():

                actual_value = features[feature]

                if actual_value != expected_value:
                    test_passed = False

                    print(
                        f"\nMismatch in {test['name']}: "
                        f"{feature}: expected {expected_value}, "
                        f"got {actual_value}"
                    )

        if test_passed:
            passed += 1
            print(f"[PASS] {test['name']}")
        else:
            failed += 1
            print(f"[FAIL] {test['name']}")

    print("\n" + "=" * 75)
    print("TEST SUMMARY")
    print("=" * 75)
    print("Total Tests :", len(TEST_CASES))
    print("Passed      :", passed)
    print("Failed      :", failed)

    if failed == 0:
        print("\nALL TESTS PASSED!")
    else:
        print("\nSOME TESTS FAILED. REVIEW FEATURE EXTRACTION.")

    print("=" * 75)


if __name__ == "__main__":
    run_tests()