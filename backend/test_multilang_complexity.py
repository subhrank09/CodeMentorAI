from multilang_complexity_analyzer import analyze_multilang_complexity


TEST_CASES = [

    {
        "name": "Python Single Loop",
        "language": "python",
        "code": """
def solve(arr):
    for x in arr:
        print(x)
""",
        "expected": "O(n)"
    },

    {
        "name": "Java Single Loop",
        "language": "java",
        "code": """
public class Main {
    public static void solve(int[] arr) {
        for (int x : arr) {
            System.out.println(x);
        }
    }
}
""",
        "expected": "O(n)"
    },

    {
        "name": "C++ Single Loop",
        "language": "cpp",
        "code": """
#include <vector>
using namespace std;

void solve(vector<int>& arr) {
    for (int x : arr) {
        cout << x;
    }
}
""",
        "expected": "O(n)"
    },

    {
        "name": "Python Nested Loops",
        "language": "python",
        "code": """
def solve(arr):
    for i in arr:
        for j in arr:
            print(i, j)
""",
        "expected": "O(n^2)"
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
        "expected": "O(n^2)"
    },

    {
        "name": "C++ Nested Loops",
        "language": "cpp",
        "code": """
void solve(int n) {
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n; j++) {
            cout << i + j;
        }
    }
}
""",
        "expected": "O(n^2)"
    },

    {
        "name": "Python Sequential Loops",
        "language": "python",
        "code": """
def solve(arr):
    for x in arr:
        print(x)

    for y in arr:
        print(y)
""",
        "expected": "O(n)"
    },

    {
        "name": "Python Recursion",
        "language": "python",
        "code": """
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)
""",
        "expected": "O(unknown)"
    },

    {
        "name": "Python Sorting",
        "language": "python",
        "code": """
def solve(arr):
    arr.sort()
""",
        "expected": "O(n log n)"
    },

    {
        "name": "Java Sorting",
        "language": "java",
        "code": """
import java.util.Arrays;

public class Main {
    public static void solve(int[] arr) {
        Arrays.sort(arr);
    }
}
""",
        "expected": "O(n log n)"
    },

    {
        "name": "C++ Sorting",
        "language": "cpp",
        "code": """
#include <algorithm>
#include <vector>
using namespace std;

void solve(vector<int>& arr) {
    sort(arr.begin(), arr.end());
}
""",
        "expected": "O(n log n)"
    }
]


def run_tests():

    passed = 0
    failed = 0

    print("=" * 70)
    print("CODEMENTOR - MULTI-LANGUAGE COMPLEXITY TESTS")
    print("=" * 70)

    for test in TEST_CASES:

        result = analyze_multilang_complexity(
            test["code"],
            test["language"]
        )

        if not result["success"]:

            failed += 1
            print("[FAIL]", test["name"], result.get("error"))
            continue

        actual = result["analysis"]["time_complexity"]

        if actual == test["expected"]:

            passed += 1
            print("[PASS]", test["name"], "->", actual)

        else:

            failed += 1
            print(
                "[FAIL]",
                test["name"],
                "| Expected:",
                test["expected"],
                "| Got:",
                actual
            )

    print("\n" + "=" * 70)
    print("TOTAL:", len(TEST_CASES))
    print("PASSED:", passed)
    print("FAILED:", failed)
    print("=" * 70)


if __name__ == "__main__":
    run_tests()