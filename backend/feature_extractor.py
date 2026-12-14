from tree_sitter import Language, Parser
import tree_sitter_python


# =========================================================
# TREE-SITTER SETUP
# =========================================================

PYTHON_LANGUAGE = Language(
    tree_sitter_python.language()
)

parser = Parser(PYTHON_LANGUAGE)


# =========================================================
# FEATURE EXTRACTION
# =========================================================

def extract_features(code):
    """
    Parse Python code using Tree-sitter and extract
    structural and lightweight semantic features.
    """

    source_code = code.encode("utf-8")

    tree = parser.parse(source_code)

    root = tree.root_node


    # =====================================================
    # FEATURE VECTOR
    # =====================================================

    features = {

        # -----------------------------
        # Original structural features
        # -----------------------------

        "function_count": 0,

        "for_loop_count": 0,

        "while_loop_count": 0,

        "if_count": 0,

        "function_calls": 0,

        "recursion": 0,

        "list_usage": 0,

        "dict_usage": 0,

        "sorting_usage": 0,

        "max_loop_depth": 0,


        # -----------------------------
        # New semantic features
        # -----------------------------

        "indexing_usage": 0,

        "range_usage": 0,

        "append_usage": 0,

        "string_method_usage": 0,

        "set_usage": 0,

        "membership_usage": 0,

        "comparison_usage": 0
    }


    # =====================================================
    # STRING METHODS
    # =====================================================

    STRING_METHODS = {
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
        "isalnum"
    }


    # =====================================================
    # TREE TRAVERSAL
    # =====================================================

    def traverse(
        node,
        loop_depth=0,
        current_function=None
    ):

        # =================================================
        # FUNCTION DEFINITION
        # =================================================

        if node.type == "function_definition":

            features["function_count"] += 1

            function_name = None

            for child in node.children:

                if child.type == "identifier":

                    function_name = (
                        child.text.decode("utf-8")
                    )

                    break

            current_function = function_name


        # =================================================
        # FOR LOOP
        # =================================================

        if node.type == "for_statement":

            features["for_loop_count"] += 1

            loop_depth += 1

            if (
                loop_depth
                > features["max_loop_depth"]
            ):

                features["max_loop_depth"] = loop_depth


        # =================================================
        # WHILE LOOP
        # =================================================

        elif node.type == "while_statement":

            features["while_loop_count"] += 1

            loop_depth += 1

            if (
                loop_depth
                > features["max_loop_depth"]
            ):

                features["max_loop_depth"] = loop_depth


        # =================================================
        # IF STATEMENT
        # =================================================

        elif node.type == "if_statement":

            features["if_count"] += 1


        # =================================================
        # INDEXING
        # =================================================

        elif node.type == "subscript":

            features["indexing_usage"] = 1


        # =================================================
        # LIST
        # =================================================

        elif node.type in [
            "list",
            "list_comprehension"
        ]:

            features["list_usage"] = 1


        # =================================================
        # DICTIONARY
        # =================================================

        elif node.type in [
            "dictionary",
            "dictionary_comprehension"
        ]:

            features["dict_usage"] = 1


        # =================================================
        # SET
        # =================================================

        elif node.type == "set":

            features["set_usage"] = 1


        # =================================================
        # COMPARISON
        # =================================================

        elif node.type == "comparison_operator":

            features["comparison_usage"] = 1


        # =================================================
        # MEMBERSHIP
        # =================================================

        elif node.type == "in_operator":

            features["membership_usage"] = 1


        # =================================================
        # FUNCTION CALL
        # =================================================

        elif node.type == "call":

            features["function_calls"] += 1


            # ---------------------------------------------
            # Inspect function call
            # ---------------------------------------------

            for child in node.children:


                # =========================================
                # ATTRIBUTE CALL
                # =========================================

                if child.type == "attribute":

                    text = (
                        child.text.decode("utf-8")
                    )


                    # -------------------------------------
                    # Sorting
                    # -------------------------------------

                    if (
                        ".sort"
                        in text
                    ):

                        features[
                            "sorting_usage"
                        ] = 1


                    # -------------------------------------
                    # Append
                    # -------------------------------------

                    if (
                        ".append"
                        in text
                    ):

                        features[
                            "append_usage"
                        ] = 1


                    # -------------------------------------
                    # String methods
                    # -------------------------------------

                    for method in STRING_METHODS:

                        if (
                            f".{method}"
                            in text
                        ):

                            features[
                                "string_method_usage"
                            ] = 1


                # =========================================
                # IDENTIFIER FUNCTION CALL
                # =========================================

                elif child.type == "identifier":

                    text = (
                        child.text.decode("utf-8")
                    )


                    # -------------------------------------
                    # sorted()
                    # -------------------------------------

                    if text in [
                        "sorted",
                        "sort"
                    ]:

                        features[
                            "sorting_usage"
                        ] = 1


                    # -------------------------------------
                    # range()
                    # -------------------------------------

                    if text == "range":

                        features[
                            "range_usage"
                        ] = 1


        # =================================================
        # RECURSION DETECTION
        # =================================================

        if (
            current_function
            and node.type == "call"
        ):

            for child in node.children:

                if child.type == "identifier":

                    called_function = (
                        child.text.decode("utf-8")
                    )

                    if (
                        called_function
                        == current_function
                    ):

                        features[
                            "recursion"
                        ] = 1


        # =================================================
        # TRAVERSE CHILDREN
        # =================================================

        for child in node.children:

            traverse(
                child,
                loop_depth,
                current_function
            )


    # =====================================================
    # START TREE TRAVERSAL
    # =====================================================

    traverse(root)


    # =====================================================
    # RETURN FEATURES
    # =====================================================

    return features


# =========================================================
# TEST
# =========================================================

if __name__ == "__main__":

    code = """
def calculate_sum(arr):

    total = 0

    for i in range(len(arr)):

        total += arr[i]

    return total
"""


    features = extract_features(code)


    print("=" * 70)

    print(
        "CODEMENTOR - FEATURE EXTRACTION V2"
    )

    print("=" * 70)


    print("\nSOURCE CODE:")

    print(code)


    print("\nEXTRACTED FEATURES:")

    for feature, value in features.items():

        print(
            f"{feature:25} : {value}"
        )


    print("\nFEATURE EXTRACTION V2 SUCCESSFUL!")

    print("=" * 70)