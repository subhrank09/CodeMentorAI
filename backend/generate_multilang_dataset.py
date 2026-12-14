import csv
import hashlib
import os
from collections import Counter

from multilang_parser import parse_code


OUTPUT_FILE = "multilang_dataset.csv"

# First milestone: Python seed dataset.
# Java and C++ will be added after this dataset passes validation.
LANGUAGE = "python"


# Each entry is a distinct algorithmic implementation.
# Complexity labels represent the expected standard input-size complexity.
SAMPLES = [
    # =========================================================
    # 1. ARRAY
    # =========================================================
    {
        "category": "Array",
        "complexity": "O(n)",
        "code": """
def find_maximum(arr):
    maximum = arr[0]
    for value in arr:
        if value > maximum:
            maximum = value
    return maximum
"""
    },
    {
        "category": "Array",
        "complexity": "O(n)",
        "code": """
def rotate_array(arr, k):
    if not arr:
        return arr
    k = k % len(arr)
    return arr[-k:] + arr[:-k]
"""
    },

    # =========================================================
    # 2. STRING
    # =========================================================
    {
        "category": "String",
        "complexity": "O(n)",
        "code": """
def is_palindrome(text):
    cleaned = text.lower().replace(" ", "")
    return cleaned == cleaned[::-1]
"""
    },
    {
        "category": "String",
        "complexity": "O(n)",
        "code": """
def count_vowels(text):
    vowels = set("aeiouAEIOU")
    count = 0
    for char in text:
        if char in vowels:
            count += 1
    return count
"""
    },

    # =========================================================
    # 3. SORTING
    # =========================================================
    {
        "category": "Sorting",
        "complexity": "O(n^2)",
        "code": """
def bubble_sort(arr):
    result = arr[:]
    n = len(result)
    for i in range(n):
        for j in range(0, n - i - 1):
            if result[j] > result[j + 1]:
                result[j], result[j + 1] = result[j + 1], result[j]
    return result
"""
    },
    {
        "category": "Sorting",
        "complexity": "O(n log n)",
        "code": """
def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    return result + left[i:] + right[j:]
"""
    },

    # =========================================================
    # 4. SEARCHING
    # =========================================================
    {
        "category": "Searching",
        "complexity": "O(n)",
        "code": """
def linear_search(arr, target):
    for index, value in enumerate(arr):
        if value == target:
            return index
    return -1
"""
    },
    {
        "category": "Searching",
        "complexity": "O(log n)",
        "code": """
def binary_search(arr, target):
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    return -1
"""
    },

    # =========================================================
    # 5. TWO POINTER
    # =========================================================
    {
        "category": "Two Pointer",
        "complexity": "O(n)",
        "code": """
def pair_sum_sorted(arr, target):
    left = 0
    right = len(arr) - 1

    while left < right:
        total = arr[left] + arr[right]

        if total == target:
            return [left, right]
        elif total < target:
            left += 1
        else:
            right -= 1

    return []
"""
    },
    {
        "category": "Two Pointer",
        "complexity": "O(n)",
        "code": """
def remove_duplicates_sorted(arr):
    if not arr:
        return []

    write = 1

    for read in range(1, len(arr)):
        if arr[read] != arr[read - 1]:
            write += 1

    return arr[:write]
"""
    },

    # =========================================================
    # 6. SLIDING WINDOW
    # =========================================================
    {
        "category": "Sliding Window",
        "complexity": "O(n)",
        "code": """
def maximum_window_sum(arr, k):
    if k <= 0 or k > len(arr):
        return None

    window_sum = sum(arr[:k])
    maximum = window_sum

    for right in range(k, len(arr)):
        window_sum += arr[right] - arr[right - k]
        maximum = max(maximum, window_sum)

    return maximum
"""
    },
    {
        "category": "Sliding Window",
        "complexity": "O(n)",
        "code": """
def longest_unique_substring(text):
    last_seen = {}
    left = 0
    best = 0

    for right, char in enumerate(text):
        if char in last_seen and last_seen[char] >= left:
            left = last_seen[char] + 1

        last_seen[char] = right
        best = max(best, right - left + 1)

    return best
"""
    },

    # =========================================================
    # 7. STACK
    # =========================================================
    {
        "category": "Stack",
        "complexity": "O(n)",
        "code": """
def valid_parentheses(text):
    stack = []
    pairs = {")": "(", "]": "[", "}": "{"}

    for char in text:
        if char in "([{":
            stack.append(char)
        elif char in pairs:
            if not stack or stack.pop() != pairs[char]:
                return False

    return len(stack) == 0
"""
    },
    {
        "category": "Stack",
        "complexity": "O(n)",
        "code": """
def next_greater_elements(arr):
    result = [-1] * len(arr)
    stack = []

    for index, value in enumerate(arr):
        while stack and arr[stack[-1]] < value:
            previous = stack.pop()
            result[previous] = value

        stack.append(index)

    return result
"""
    },

    # =========================================================
    # 8. QUEUE
    # =========================================================
    {
        "category": "Queue",
        "complexity": "O(n)",
        "code": """
from collections import deque

def queue_processing(items):
    queue = deque(items)
    result = []

    while queue:
        result.append(queue.popleft())

    return result
"""
    },
    {
        "category": "Queue",
        "complexity": "O(n)",
        "code": """
from collections import deque

def generate_binary_numbers(n):
    queue = deque(["1"])
    result = []

    for _ in range(n):
        current = queue.popleft()
        result.append(current)
        queue.append(current + "0")
        queue.append(current + "1")

    return result
"""
    },

    # =========================================================
    # 9. LINKED LIST
    # =========================================================
    {
        "category": "Linked List",
        "complexity": "O(n)",
        "code": """
class Node:
    def __init__(self, value):
        self.value = value
        self.next = None

def reverse_linked_list(head):
    previous = None
    current = head

    while current:
        following = current.next
        current.next = previous
        previous = current
        current = following

    return previous
"""
    },
    {
        "category": "Linked List",
        "complexity": "O(n)",
        "code": """
def has_cycle(head):
    slow = head
    fast = head

    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next

        if slow is fast:
            return True

    return False
"""
    },

    # =========================================================
    # 10. TREE
    # =========================================================
    {
        "category": "Tree",
        "complexity": "O(n)",
        "code": """
class TreeNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

def inorder_traversal(root):
    result = []

    def visit(node):
        if node is None:
            return

        visit(node.left)
        result.append(node.value)
        visit(node.right)

    visit(root)
    return result
"""
    },
    {
        "category": "Tree",
        "complexity": "O(n)",
        "code": """
def tree_height(root):
    if root is None:
        return 0

    left_height = tree_height(root.left)
    right_height = tree_height(root.right)

    return 1 + max(left_height, right_height)
"""
    },

    # =========================================================
    # 11. GRAPH
    # =========================================================
    {
        "category": "Graph",
        "complexity": "O(V+E)",
        "code": """
def depth_first_search(graph, start):
    visited = set()
    stack = [start]
    order = []

    while stack:
        vertex = stack.pop()

        if vertex in visited:
            continue

        visited.add(vertex)
        order.append(vertex)

        for neighbor in graph[vertex]:
            if neighbor not in visited:
                stack.append(neighbor)

    return order
"""
    },
    {
        "category": "Graph",
        "complexity": "O(V+E)",
        "code": """
from collections import deque

def breadth_first_search(graph, start):
    visited = {start}
    queue = deque([start])
    order = []

    while queue:
        vertex = queue.popleft()
        order.append(vertex)

        for neighbor in graph[vertex]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return order
"""
    },

    # =========================================================
    # 12. GREEDY
    # =========================================================
    {
        "category": "Greedy",
        "complexity": "O(n log n)",
        "code": """
def activity_selection(activities):
    activities = sorted(activities, key=lambda item: item[1])

    selected = []
    last_finish = float("-inf")

    for start, finish in activities:
        if start >= last_finish:
            selected.append((start, finish))
            last_finish = finish

    return selected
"""
    },
    {
        "category": "Greedy",
        "complexity": "O(n log n)",
        "code": """
def fractional_knapsack(items, capacity):
    items = sorted(
        items,
        key=lambda item: item[0] / item[1],
        reverse=True
    )

    total_value = 0.0

    for value, weight in items:
        if capacity <= 0:
            break

        taken = min(weight, capacity)
        total_value += taken * (value / weight)
        capacity -= taken

    return total_value
"""
    },

    # =========================================================
    # 13. DYNAMIC PROGRAMMING
    # =========================================================
    {
        "category": "Dynamic Programming",
        "complexity": "O(n)",
        "code": """
def fibonacci_dp(n):
    if n <= 1:
        return n

    dp = [0] * (n + 1)
    dp[1] = 1

    for index in range(2, n + 1):
        dp[index] = dp[index - 1] + dp[index - 2]

    return dp[n]
"""
    },
    {
        "category": "Dynamic Programming",
        "complexity": "O(nC)",
        "code": """
def zero_one_knapsack(weights, values, capacity):
    dp = [0] * (capacity + 1)

    for index in range(len(weights)):
        for current in range(capacity, weights[index] - 1, -1):
            dp[current] = max(
                dp[current],
                values[index] + dp[current - weights[index]]
            )

    return dp[capacity]
"""
    },

    # =========================================================
    # 14. HASHING
    # =========================================================
    {
        "category": "Hashing",
        "complexity": "O(n)",
        "code": """
def frequency_counter(items):
    frequency = {}

    for item in items:
        frequency[item] = frequency.get(item, 0) + 1

    return frequency
"""
    },
    {
        "category": "Hashing",
        "complexity": "O(n)",
        "code": """
def two_sum_hash(items, target):
    seen = {}

    for index, value in enumerate(items):
        complement = target - value

        if complement in seen:
            return [seen[complement], index]

        seen[value] = index

    return []
"""
    },

    # =========================================================
    # 15. RECURSION
    # =========================================================
    {
        "category": "Recursion",
        "complexity": "O(n)",
        "code": """
def factorial_recursive(n):
    if n <= 1:
        return 1

    return n * factorial_recursive(n - 1)
"""
    },
    {
        "category": "Recursion",
        "complexity": "O(log n)",
        "code": """
def recursive_binary_search(arr, target, low, high):
    if low > high:
        return -1

    mid = (low + high) // 2

    if arr[mid] == target:
        return mid

    if arr[mid] < target:
        return recursive_binary_search(
            arr, target, mid + 1, high
        )

    return recursive_binary_search(
        arr, target, low, mid - 1
    )
"""
    },
]


def normalize_code(code):
    """Normalize whitespace without changing program semantics."""
    return "\n".join(
        line.rstrip()
        for line in code.strip().splitlines()
    )


def code_hash(code):
    """Generate a stable hash for duplicate detection."""
    normalized = normalize_code(code)
    return hashlib.sha256(normalized.encode("utf-8")).hexdigest()


def validate_python_code(code):
    """Validate code using the project's Tree-sitter parser."""
    try:
        result = parse_code(code, LANGUAGE)

        if not result.get("success", True):
            return False, result.get("syntax_errors", [])

        if result.get("has_error", False):
            return False, result.get("syntax_errors", [])

        return True, []

    except Exception as error:
        return False, [str(error)]


def generate_dataset():
    records = []
    seen_hashes = set()

    category_counts = Counter()
    rejected = []

    for sample in SAMPLES:
        code = normalize_code(sample["code"])
        category = sample["category"]
        complexity = sample["complexity"]

        digest = code_hash(code)

        if digest in seen_hashes:
            print("[DUPLICATE SKIPPED]", category)
            continue

        is_valid, errors = validate_python_code(code)

        if not is_valid:
            rejected.append({
                "category": category,
                "errors": errors
            })
            print("[INVALID]", category, errors)
            continue

        seen_hashes.add(digest)
        category_counts[category] += 1

        records.append({
            "sample_id": "CM{:04d}".format(len(records) + 1),
            "language": LANGUAGE,
            "code": code,
            "algorithm_category": category,
            "time_complexity": complexity,
            "code_hash": digest
        })

    if not records:
        raise RuntimeError("No valid samples generated.")

    fieldnames = [
        "sample_id",
        "language",
        "code",
        "algorithm_category",
        "time_complexity",
        "code_hash"
    ]

    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(records)

    print("\n" + "=" * 55)
    print("CODEMENTOR DATASET GENERATION REPORT")
    print("=" * 55)

    print("Language          :", LANGUAGE)
    print("Total samples     :", len(records))
    print("Rejected samples  :", len(rejected))
    print("Duplicate samples :", len(SAMPLES) - len(records) - len(rejected))
    print("Unique categories :", len(category_counts))

    print("\nCATEGORY DISTRIBUTION")
    print("-" * 55)

    for category in sorted(category_counts):
        print("{:<25} {}".format(category, category_counts[category]))

    print("\nDataset saved to:", os.path.abspath(OUTPUT_FILE))

    if rejected:
        print("\nREJECTED SAMPLES")
        for item in rejected:
            print(item)

    print("\nNOTE: This is the initial curated seed dataset.")
    print("Do not interpret its size as sufficient for production ML training.")


if __name__ == "__main__":
    generate_dataset()