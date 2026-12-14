import re


def classify_multilang_algorithm(code, features=None):
    source = code.lower()
    features = features or {}

    def has(*patterns):
        return any(re.search(pattern, source) for pattern in patterns)

    category = "Array"
    confidence = "Low"
    reason = "No distinctive algorithm pattern was identified."

    # Specific patterns first
    if has(r"\b(bfs|breadth.?first)\b", r"\bdfs|depth.?first\b") or (
        has(r"adjacency", r"adj\[", r"visited")
        and has(r"queue", r"stack")
    ):
        category, confidence = "Graph", "Medium"
        reason = "Graph traversal or adjacency-based operations were detected."

    elif has(r"\b(tree|treenode|treenode|binary.?tree)\b", r"\b(inorder|preorder|postorder)\b"):
        category, confidence = "Tree", "Medium"
        reason = "Tree-related structures or traversal patterns were detected."

    elif has(r"\b(dp|memo|memoization|tabulation)\b", r"\b(memo|cache)\b") or (
        has(r"\b(fib|fibonacci|knapsack|lcs)\b")
    ):
        category, confidence = "Dynamic Programming", "Medium"
        reason = "Memoization, tabulation, or a common dynamic programming pattern was detected."

    elif has(r"\b(two.?pointer|left\s*=\s*0)", r"\bright\s*=\s*len", r"\bleft\s*<\s*right"):
        category, confidence = "Two Pointer", "Medium"
        reason = "Two-index traversal patterns were detected."

    elif has(r"\b(sliding.?window|window.?size)\b") or (
        has(r"\bleft\b", r"\bright\b")
        and has(r"\bwindow\b", r"\bcurrent.?sum\b")
    ):
        category, confidence = "Sliding Window", "Medium"
        reason = "A moving-window pattern was detected."

    elif has(r"\bstack\b", r"\bpush\b", r"\bpop\b", r"\bdeque\b"):
        category, confidence = "Stack", "Low"
        reason = "Stack-related operations or data structures were detected."

    elif has(r"\b(queue|enqueue|dequeue)\b", r"\bpriority_queue\b"):
        category, confidence = "Queue", "Low"
        reason = "Queue-related operations or data structures were detected."

    elif has(r"\blinked.?list\b", r"\blistnode\b", r"\bnext\s*="):
        category, confidence = "Linked List", "Medium"
        reason = "Linked-list node or pointer patterns were detected."

    elif has(r"\b(binary.?search)\b") or (
        has(r"\bmid\b", r"\bmiddle\b")
        and has(r"\blow\b", r"\bhigh\b")
        and has(r"\bwhile\b")
    ):
        category, confidence = "Searching", "Medium"
        reason = "Binary-search style boundary and midpoint operations were detected."

    elif has(r"\bsort\s*\(", r"\bsorted\s*\(", r"\bquicksort\b", r"\bmergesort\b", r"\bbubblesort\b"):
        category, confidence = "Sorting", "Medium"
        reason = "Sorting functions or sorting algorithm names were detected."

    elif has(r"\b(hashmap|unordered_map|hash_map|dictionary|dict)\b"):
        category, confidence = "Hashing", "Medium"
        reason = "Hash-map or dictionary usage was detected."

    elif has(r"\b(greedy|locally optimal)\b", r"\b(activity.?selection|fractional.?knapsack)\b"):
        category, confidence = "Greedy", "Low"
        reason = "A common greedy algorithm pattern was detected."

    elif has(r"\b(recursion|recursive)\b") or features.get("recursion", 0):
        category, confidence = "Recursion", "Medium"
        reason = "Recursive calls or recursion-related identifiers were detected."

    elif has(
    r"\bstring\b",
    r"\.substring\s*\(",
    r"\.charat\s*\(",
    r"\bstrcmp\s*\(",
    r"\bstrlen\s*\("
) and not has(r"\b(system\.out\.println|print)\b"):
        category, confidence = "String", "Low"
        reason = "String-related operations were detected."

    elif features.get("dict_usage", 0) or features.get("set_usage", 0):
        category, confidence = "Hashing", "Low"
        reason = "Map or set collection usage was detected."

    elif features.get("sorting_usage", 0):
        category, confidence = "Sorting", "Low"
        reason = "A sorting operation was detected."

    elif features.get("list_usage", 0) or features.get("append_usage", 0):
        category, confidence = "Array", "Low"
        reason = "Sequential collection operations were detected."

    return {
        "category": category,
        "method": "Rule-based heuristic",
        "confidence_level": confidence,
        "reason": reason
    }