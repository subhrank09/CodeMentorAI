from multilang_parser import parse_code, normalize_language


# ============================================================
# CODEMENTOR - MULTI-LANGUAGE FEATURE EXTRACTOR
# ============================================================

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
    "comparison_usage",
]


# ============================================================
# LANGUAGE-SPECIFIC NODE TYPES
# ============================================================

FUNCTION_NODES = {
    "python": {"function_definition"},
    "java": {"method_declaration", "constructor_declaration"},
    "cpp": {"function_definition"},
}

FOR_LOOP_NODES = {
    "python": {"for_statement"},
    "java": {"for_statement", "enhanced_for_statement"},
    "cpp": {"for_statement", "for_range_loop"},
}   

WHILE_LOOP_NODES = {
    "python": {"while_statement"},
    "java": {"while_statement", "do_statement"},
    "cpp": {"while_statement", "do_statement"},
}

IF_NODES = {
    "python": {"if_statement"},
    "java": {"if_statement"},
    "cpp": {"if_statement"},
}

CALL_NODES = {
    "python": {"call"},
    "java": {"method_invocation", "object_creation_expression"},
    "cpp": {"call_expression"},
}

INDEX_NODES = {
    "python": {"subscript"},
    "java": {"array_access"},
    "cpp": {"subscript_expression"},
}

COMPARISON_NODES = {
    "python": {"comparison_operator"},
    "java": {"binary_expression", "instanceof_expression"},
    "cpp": {"binary_expression"},
}


# ============================================================
# HELPER: TREE TRAVERSAL
# ============================================================

def walk_tree(node):
    """Yield every node in a syntax tree."""

    yield node

    for child in node.children:
        yield from walk_tree(child)


# ============================================================
# HELPER: GET NODE TEXT
# ============================================================

def node_text(node):
    """Safely return the source text represented by a node."""

    return node.text.decode(
        "utf-8",
        errors="replace"
    ) if node.text else ""


# ============================================================
# HELPER: FIND IDENTIFIERS
# ============================================================

def get_identifiers(node):
    """Collect identifier names from a subtree."""

    identifiers = []

    for child in walk_tree(node):
        if child.type in {
            "identifier",
            "field_identifier"
        }:
            identifiers.append(node_text(child))

    return identifiers


# ============================================================
# HELPER: FUNCTION NAME
# ============================================================

def get_function_name(node, language):
    """
    Extract a function or method name.

    Python and Java expose a name field.
    C++ function names are obtained from the declarator.
    """

    if language in {"python", "java"}:

        name_node = node.child_by_field_name("name")

        if name_node:
            return node_text(name_node)

    if language == "cpp":

        declarator = node.child_by_field_name(
            "declarator"
        )

        if declarator:

            # Prefer the identifier inside a function declarator.
            for child in walk_tree(declarator):

                if child.type == "function_declarator":

                    identifiers = get_identifiers(child)

                    if identifiers:
                        return identifiers[0]

            identifiers = get_identifiers(declarator)

            if identifiers:
                return identifiers[0]

    return None


# ============================================================
# HELPER: GET CALLED FUNCTION NAME
# ============================================================

def get_call_name(node, language):
    """Extract the called function or method name."""

    if language == "python":

        function_node = node.child_by_field_name(
            "function"
        )

        if function_node:
            return node_text(function_node).split(".")[-1]

    if language == "java":

        name_node = node.child_by_field_name("name")

        if name_node:
            return node_text(name_node)

    if language == "cpp":

        function_node = node.child_by_field_name(
            "function"
        )

        if function_node:
            return node_text(function_node).split("::")[-1].split(".")[-1]

    return node_text(node).split("(")[0].split(".")[-1]


# ============================================================
# HELPER: LOOP DEPTH
# ============================================================

def calculate_loop_depth(node, language, depth=0):
    """Find maximum nested loop depth."""

    loop_nodes = (
        FOR_LOOP_NODES[language]
        | WHILE_LOOP_NODES[language]
    )

    current_depth = depth

    if node.type in loop_nodes:
        current_depth += 1

    maximum = current_depth

    for child in node.children:

        child_depth = calculate_loop_depth(
            child,
            language,
            current_depth
        )

        maximum = max(maximum, child_depth)

    return maximum


# ============================================================
# HELPER: LANGUAGE-SPECIFIC COLLECTION DETECTION
# ============================================================

def detect_collection_usage(root, language, features):
    """
    Detect common collection structures across Python,
    Java and C++.

    This is heuristic detection based on syntax and
    recognized collection type names.
    """

    source = node_text(root)

    if language == "python":

        for node in walk_tree(root):

            if node.type in {
                "list",
                "list_comprehension"
            }:
                features["list_usage"] = 1

            if node.type in {
                "dictionary",
                "dictionary_comprehension"
            }:
                features["dict_usage"] = 1

            if node.type == "set":
                features["set_usage"] = 1

    elif language == "java":

        # Sequence and collection structures
        java_list_types = [
            "ArrayList",
            "LinkedList",
            "Vector",
            "Stack",
            "Queue",
            "Deque",
            "List<",
            "Collection<",
            "int[]",
            "String[]",
            "double[]",
            "char[]"
        ]

        if any(name in source for name in java_list_types):
            features["list_usage"] = 1

        # Key-value structures
        java_map_types = [
            "HashMap",
            "TreeMap",
            "LinkedHashMap",
            "Hashtable",
            "Map<"
        ]

        if any(name in source for name in java_map_types):
            features["dict_usage"] = 1

        # Set structures
        java_set_types = [
            "HashSet",
            "TreeSet",
            "LinkedHashSet",
            "Set<"
        ]

        if any(name in source for name in java_set_types):
            features["set_usage"] = 1

    elif language == "cpp":

        # Sequence containers
        cpp_list_types = [
            "vector<",
            "array<",
            "list<",
            "deque<",
            "forward_list<",
            "string"
        ]

        if any(name in source for name in cpp_list_types):
            features["list_usage"] = 1

        # Key-value containers
        cpp_map_types = [
            "map<",
            "unordered_map<",
            "multimap<",
            "unordered_multimap<"
        ]

        if any(name in source for name in cpp_map_types):
            features["dict_usage"] = 1

        # Set containers
        cpp_set_types = [
            "set<",
            "unordered_set<",
            "multiset<",
            "unordered_multiset<"
        ]

        if any(name in source for name in cpp_set_types):
            features["set_usage"] = 1


# ============================================================
# MAIN FEATURE EXTRACTION
# ============================================================

def extract_multilang_features(code, language):
    """
    Extract common structural features from Python, Java,
    and C++ source code.

    Pipeline:
        Source Code
             |
             v
        Language Normalization
             |
             v
        Tree-sitter Parsing
             |
             v
        Syntax Validation
             |
             v
        Structural Feature Extraction
             |
             v
        Feature Dictionary
    """

    language = normalize_language(language)

    parsed = parse_code(code, language)

    if parsed["has_error"]:

        return {
            "success": False,
            "language": language,
            "syntax_errors": parsed["syntax_errors"],
            "features": None,
        }

    root = parsed["root_node"]

    features = {
        feature: 0
        for feature in FEATURE_COLUMNS
    }

    all_nodes = list(walk_tree(root))

    # --------------------------------------------------------
    # 1. FUNCTION COUNT
    # --------------------------------------------------------

    function_nodes = [
        node
        for node in all_nodes
        if node.type in FUNCTION_NODES[language]
    ]

    features["function_count"] = len(function_nodes)

    # --------------------------------------------------------
    # 2. LOOP COUNTS
    # --------------------------------------------------------

    for node in all_nodes:

        if node.type in FOR_LOOP_NODES[language]:
            features["for_loop_count"] += 1

        if node.type in WHILE_LOOP_NODES[language]:
            features["while_loop_count"] += 1

        if node.type in IF_NODES[language]:
            features["if_count"] += 1

    # --------------------------------------------------------
    # 3. MAXIMUM LOOP DEPTH
    # --------------------------------------------------------

    features["max_loop_depth"] = calculate_loop_depth(
        root,
        language
    )

    # --------------------------------------------------------
    # 4. FUNCTION CALLS
    # --------------------------------------------------------

    call_nodes = [
        node
        for node in all_nodes
        if node.type in CALL_NODES[language]
    ]

    features["function_calls"] = len(call_nodes)

    # --------------------------------------------------------
    # 5. INDEXING
    # --------------------------------------------------------

    if any(
        node.type in INDEX_NODES[language]
        for node in all_nodes
    ):
        features["indexing_usage"] = 1


    # --------------------------------------------------------
    # 6. COMPARISON OPERATORS
    # --------------------------------------------------------

    comparison_operators = {
        "==", "!=", "<", ">", "<=", ">=",
        "===", "!=="
    }

    for node in all_nodes:

        if language == "python":

            if node.type == "comparison_operator":
                features["comparison_usage"] = 1
                break

        elif language in {"java", "cpp"}:

            if node.type == "binary_expression":

                operator_node = node.child_by_field_name(
                    "operator"
                )

                if operator_node and node_text(
                    operator_node
                ) in comparison_operators:

                    features["comparison_usage"] = 1
                    break

            if (
                language == "java"
                and node.type == "instanceof_expression"
            ):

                features["comparison_usage"] = 1
                break

    # --------------------------------------------------------
    # 7. COLLECTION USAGE
    # --------------------------------------------------------

    detect_collection_usage(
        root,
        language,
        features
    )

    # --------------------------------------------------------
    # 8. LANGUAGE-SPECIFIC CALL FEATURES
    # --------------------------------------------------------

    sorting_methods = {
        "sort",
        "sorted",
        "stable_sort",
        "sort_by"
    }

    append_methods = {
        "append",
        "add",
        "push_back",
        "emplace_back"
    }

    string_methods = {
        "lower",
        "upper",
        "strip",
        "split",
        "join",
        "replace",
        "startswith",
        "endswith",
        "find",
        "count",
        "isdigit",
        "isalpha",
        "contains",
        "substring",
        "trim",
        "toLowerCase",
        "toUpperCase"
    }

    for node in call_nodes:

        called_name = get_call_name(
            node,
            language
        )

        if not called_name:
            continue

        if called_name in sorting_methods:
            features["sorting_usage"] = 1

        if called_name in append_methods:
            features["append_usage"] = 1

        if called_name in string_methods:
            features["string_method_usage"] = 1

        if called_name == "range":
            features["range_usage"] = 1

        if called_name == "contains":
            features["membership_usage"] = 1

    # --------------------------------------------------------
    # 9. PYTHON MEMBERSHIP OPERATOR
    # --------------------------------------------------------

    if language == "python":

        if any(
            node.type == "in_operator"
            for node in all_nodes
        ):
            features["membership_usage"] = 1

    # --------------------------------------------------------
    # 10. RECURSION DETECTION
    # --------------------------------------------------------

    for function_node in function_nodes:

        function_name = get_function_name(
            function_node,
            language
        )

        if not function_name:
            continue

        for node in walk_tree(function_node):

            if node.type not in CALL_NODES[language]:
                continue

            called_name = get_call_name(
                node,
                language
            )

            if called_name == function_name:

                features["recursion"] = 1
                break

        if features["recursion"] == 1:
            break

    # --------------------------------------------------------
    # FINAL RESULT
    # --------------------------------------------------------

    return {
        "success": True,
        "language": language,
        "features": features,
        "feature_count": len(features),
        "node_count": parsed["node_count"],
    }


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

    print("=" * 70)
    print("CODEMENTOR - MULTI-LANGUAGE FEATURE EXTRACTION")
    print("=" * 70)

    for language, code in test_codes.items():

        result = extract_multilang_features(
            code,
            language
        )

        print("\nLANGUAGE:", language.upper())
        print("-" * 50)

        if result["success"]:

            print("Feature Count:", result["feature_count"])
            print("Node Count:", result["node_count"])

            for feature, value in result["features"].items():

                print(
                    f"{feature:25}: {value}"
                )

        else:

            print("Syntax validation failed.")
            print(result["syntax_errors"])

    print("\n" + "=" * 70)
    print("MULTI-LANGUAGE FEATURE EXTRACTION TEST COMPLETED")
    print("=" * 70)