import ast
import re


def _get_recursive_call_info(code):
    """
    Analyze recursive calls in Python code.

    Returns:
        {
            "recursive": bool,
            "recursive_calls": int,
            "linear_recursion": bool,
            "branching_recursion": bool,
            "reason": str
        }
    """

    try:
        tree = ast.parse(code)
    except SyntaxError:
        return {
            "recursive": False,
            "recursive_calls": 0,
            "linear_recursion": False,
            "branching_recursion": False,
            "reason": "Unable to parse the code for recursive complexity analysis."
        }

    function_info = []

    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef):

            function_name = node.name
            recursive_calls = []

            for child in ast.walk(node):
                if (
                    isinstance(child, ast.Call)
                    and isinstance(child.func, ast.Name)
                    and child.func.id == function_name
                ):
                    recursive_calls.append(child)

            if recursive_calls:
                function_info.append(
                    {
                        "function": function_name,
                        "calls": recursive_calls
                    }
                )

    if not function_info:
        return {
            "recursive": False,
            "recursive_calls": 0,
            "linear_recursion": False,
            "branching_recursion": False,
            "reason": ""
        }

    total_recursive_calls = sum(
        len(item["calls"]) for item in function_info
    )

    # ---------------------------------------------------------
    # Check whether recursive argument changes by a constant
    # Example:
    # factorial(n - 1)
    # factorial(n + 1)
    # factorial(n - 2)
    # ---------------------------------------------------------

    linear_recursion = False

    for item in function_info:
        for call in item["calls"]:

            if not call.args:
                continue

            argument = call.args[0]

            if isinstance(argument, ast.BinOp):

                if (
                    isinstance(argument.left, ast.Name)
                    and isinstance(argument.op, (ast.Sub, ast.Add))
                    and isinstance(argument.right, ast.Constant)
                    and isinstance(argument.right.value, (int, float))
                ):
                    linear_recursion = True

    # ---------------------------------------------------------
    # One recursive call with n-1 -> O(n)
    # ---------------------------------------------------------

    if total_recursive_calls == 1 and linear_recursion:

        return {
            "recursive": True,
            "recursive_calls": total_recursive_calls,
            "linear_recursion": True,
            "branching_recursion": False,
            "reason": (
                "A single recursive call reduces the input size by a "
                "constant amount at each step, giving a linear recursion depth."
            )
        }

    # ---------------------------------------------------------
    # Multiple recursive calls -> potentially exponential
    # Example:
    #
    # fibonacci(n):
    #     return fibonacci(n-1) + fibonacci(n-2)
    # ---------------------------------------------------------

    if total_recursive_calls >= 2 and linear_recursion:

        return {
            "recursive": True,
            "recursive_calls": total_recursive_calls,
            "linear_recursion": True,
            "branching_recursion": True,
            "reason": (
                "Multiple recursive calls reduce the input size recursively, "
                "creating a branching recursion tree."
            )
        }

    # ---------------------------------------------------------
    # Recursion detected but pattern is unclear
    # ---------------------------------------------------------

    return {
        "recursive": True,
        "recursive_calls": total_recursive_calls,
        "linear_recursion": False,
        "branching_recursion": False,
        "reason": (
            "Recursion is detected, but the recursive growth pattern "
            "cannot be determined reliably."
        )
    }


def analyze_complexity(code):

    # ---------------------------------------------------------
    # Basic structural checks
    # ---------------------------------------------------------

    recursive_info = _get_recursive_call_info(code)

    has_sorting = bool(
        re.search(
            r"\.sort\s*\(|\bsorted\s*\(",
            code
        )
    )

    # Count loop nesting using indentation-based approximation
    lines = code.splitlines()

    loop_depth = 0
    max_loop_depth = 0
    loop_lines = []

    for line in lines:

        stripped = line.strip()

        if not stripped:
            continue

        indent = len(line) - len(line.lstrip())

        if stripped.startswith("for ") or stripped.startswith("while "):
            loop_lines.append((indent, stripped))

    # Calculate approximate nesting depth
    for i, (indent, _) in enumerate(loop_lines):

        depth = 1

        for previous_indent, _ in loop_lines[:i]:

            if previous_indent < indent:
                depth += 1

        max_loop_depth = max(max_loop_depth, depth)

    # ---------------------------------------------------------
    # RECURSION
    # ---------------------------------------------------------

    if recursive_info["recursive"]:

        # One recursive call reducing n by constant
        if (
            recursive_info["linear_recursion"]
            and not recursive_info["branching_recursion"]
        ):

            return {
                "time_complexity": "O(n)",
                "reason": (
                    "A single recursive call reduces the input size by "
                    "a constant amount at each step, resulting in O(n) "
                    "recursive depth."
                )
            }

        # Multiple recursive calls
        if recursive_info["branching_recursion"]:

            return {
                "time_complexity": "O(2^n)",
                "reason": (
                    "Multiple recursive calls create a branching recursion "
                    "tree. For this prototype, such linear-argument branching "
                    "recursion is approximated as O(2^n)."
                )
            }

        return {
            "time_complexity": "O(unknown)",
            "reason": recursive_info["reason"]
        }

    # ---------------------------------------------------------
    # SORTING
    # ---------------------------------------------------------

    if has_sorting:

        return {
            "time_complexity": "O(n log n)",
            "reason": (
                "A sorting operation is detected. The prototype assumes "
                "the standard comparison-based sorting complexity of O(n log n)."
            )
        }

    # ---------------------------------------------------------
    # NO LOOPS
    # ---------------------------------------------------------

    if len(loop_lines) == 0:

        return {
            "time_complexity": "O(1)",
            "reason": (
                "No loops or recursion are detected, so the prototype "
                "classifies the operation as constant time."
            )
        }

    # ---------------------------------------------------------
    # NESTED LOOPS
    # ---------------------------------------------------------

    if max_loop_depth >= 2:

        return {
            "time_complexity": "O(n²)",
            "reason": (
                "Nested loops are detected. The current prototype assumes "
                "each nested loop depends on the input size, resulting in O(n²)."
            )
        }

    # ---------------------------------------------------------
    # SINGLE / SEQUENTIAL LOOPS
    # ---------------------------------------------------------

    return {
        "time_complexity": "O(n)",
        "reason": (
            "A linear loop pattern is detected. The prototype assumes "
            "the loop traverses input-sized data, resulting in O(n)."
        )
    }