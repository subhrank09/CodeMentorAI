from tree_sitter import Language, Parser

import tree_sitter_python
import tree_sitter_java
import tree_sitter_cpp


# ============================================================
# CODEMENTOR - MULTI-LANGUAGE TREE-SITTER PARSER
# ============================================================

SUPPORTED_LANGUAGES = {
    "python": tree_sitter_python.language,
    "java": tree_sitter_java.language,
    "cpp": tree_sitter_cpp.language,
}


# ============================================================
# LANGUAGE ALIASES
# ============================================================

LANGUAGE_ALIASES = {
    "py": "python",
    "python": "python",

    "java": "java",

    "c++": "cpp",
    "cpp": "cpp",
    "cxx": "cpp",
}


# ============================================================
# INITIALIZE TREE-SITTER LANGUAGES
# ============================================================

LANGUAGE_OBJECTS = {
    name: Language(grammar())
    for name, grammar in SUPPORTED_LANGUAGES.items()
}


# ============================================================
# CREATE PARSERS
# ============================================================

PARSERS = {
    name: Parser(language)
    for name, language in LANGUAGE_OBJECTS.items()
}


# ============================================================
# NORMALIZE LANGUAGE
# ============================================================

def normalize_language(language: str) -> str:
    """
    Normalize language names and aliases.

    Examples:
        Python -> python
        C++    -> cpp
        CXX    -> cpp
    """

    if not isinstance(language, str):
        raise ValueError("Language must be a string.")

    normalized = LANGUAGE_ALIASES.get(
        language.lower().strip()
    )

    if normalized is None:
        raise ValueError(
            f"Unsupported language: {language}. "
            f"Supported languages: Python, Java, C++."
        )

    return normalized


# ============================================================
# COLLECT PARSER ERRORS
# ============================================================

def collect_syntax_errors(root_node):
    """
    Collect Tree-sitter ERROR and missing nodes.

    Returns line and column information.
    """

    errors = []

    def traverse(node):

        if node.type == "ERROR" or node.is_missing:

            errors.append({
                "type": (
                    "missing_token"
                    if node.is_missing
                    else "syntax_error"
                ),

                "node_type": node.type,

                "line": node.start_point.row + 1,

                "column": node.start_point.column + 1,

                "message": (
                    f"Unexpected or missing syntax near "
                    f"'{node.text.decode('utf-8', errors='replace')}'"
                )
            })

        for child in node.children:
            traverse(child)

    traverse(root_node)

    return errors


# ============================================================
# PARSE SOURCE CODE
# ============================================================

def parse_code(code: str, language: str) -> dict:
    """
    Parse source code using the selected Tree-sitter grammar.

    Pipeline:
        Source Code
             |
             v
        Language Normalization
             |
             v
        Grammar Selection
             |
             v
        Tree-sitter Parsing
             |
             v
        Syntax Tree
             |
             v
        Error Collection
    """

    if not isinstance(code, str) or not code.strip():

        raise ValueError(
            "Source code cannot be empty."
        )

    language = normalize_language(language)

    parser = PARSERS[language]

    source_code = code.encode("utf-8")

    tree = parser.parse(source_code)

    root = tree.root_node

    syntax_errors = collect_syntax_errors(root)

    return {
        "language": language,

        "tree": tree,

        "root_node": root,

        "has_error": root.has_error,

        "syntax_errors": syntax_errors,

        "node_count": count_nodes(root)
    }


# ============================================================
# COUNT TREE NODES
# ============================================================

def count_nodes(root_node) -> int:
    """
    Count total nodes in the syntax tree.
    """

    count = 1

    for child in root_node.children:
        count += count_nodes(child)

    return count


# ============================================================
# LOCAL TESTING
# ============================================================

if __name__ == "__main__":

    test_codes = {

        "python": """
def find_max(arr):
    maximum = arr[0]

    for num in arr:
        if num > maximum:
            maximum = num

    return maximum
""",

        "java": """
public class Main {

    public static int findMax(int[] arr) {

        int maximum = arr[0];

        for (int num : arr) {

            if (num > maximum) {
                maximum = num;
            }
        }

        return maximum;
    }
}
""",

        "cpp": """
#include <iostream>
#include <vector>

using namespace std;

int findMax(vector<int>& arr) {

    int maximum = arr[0];

    for (int num : arr) {

        if (num > maximum) {
            maximum = num;
        }
    }

    return maximum;
}
"""
    }

    print("=" * 65)
    print("CODEMENTOR - MULTI-LANGUAGE PARSER TEST")
    print("=" * 65)

    for language, code in test_codes.items():

        result = parse_code(code, language)

        print(f"\nLANGUAGE: {language.upper()}")

        print("-" * 45)

        print(
            "Root Node:",
            result["root_node"].type
        )

        print(
            "Total Nodes:",
            result["node_count"]
        )

        print(
            "Has Parser Errors:",
            result["has_error"]
        )

        print(
            "Syntax Errors:",
            result["syntax_errors"]
        )

    print("\n" + "=" * 65)
    print("MULTI-LANGUAGE PARSING TEST COMPLETED")
    print("=" * 65)