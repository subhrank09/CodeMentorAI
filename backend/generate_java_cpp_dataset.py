import csv
import hashlib
import os
from collections import Counter

from multilang_parser import parse_code


OUTPUT_FILE = "multilang_dataset.csv"
PYTHON_DATASET = "multilang_dataset.csv"

COLUMNS = [
    "sample_id",
    "language",
    "code",
    "algorithm_category",
    "time_complexity",
    "code_hash"
]


JAVA_SAMPLES = [
    # ARRAY
    ("Array", "O(n)", """
public class Main {
    public static int findMax(int[] arr) {
        int max = arr[0];
        for (int x : arr) {
            if (x > max) max = x;
        }
        return max;
    }
}
"""),
    ("Array", "O(n)", """
public class Main {
    public static void reverse(int[] arr) {
        int left = 0;
        int right = arr.length - 1;
        while (left < right) {
            int temp = arr[left];
            arr[left] = arr[right];
            arr[right] = temp;
            left++;
            right--;
        }
    }
}
"""),

    # STRING
    ("String", "O(n)", """
public class Main {
    public static boolean isPalindrome(String s) {
        int left = 0;
        int right = s.length() - 1;
        while (left < right) {
            if (s.charAt(left) != s.charAt(right)) return false;
            left++;
            right--;
        }
        return true;
    }
}
"""),
    ("String", "O(n)", """
public class Main {
    public static int countVowels(String s) {
        int count = 0;
        for (int i = 0; i < s.length(); i++) {
            char c = Character.toLowerCase(s.charAt(i));
            if ("aeiou".indexOf(c) >= 0) count++;
        }
        return count;
    }
}
"""),

    # SORTING
    ("Sorting", "O(n^2)", """
public class Main {
    public static void bubbleSort(int[] arr) {
        for (int i = 0; i < arr.length; i++) {
            for (int j = 0; j < arr.length - i - 1; j++) {
                if (arr[j] > arr[j + 1]) {
                    int temp = arr[j];
                    arr[j] = arr[j + 1];
                    arr[j + 1] = temp;
                }
            }
        }
    }
}
"""),
    ("Sorting", "O(n log n)", """
import java.util.Arrays;

public class Main {
    public static void mergeSort(int[] arr) {
        Arrays.sort(arr);
    }
}
"""),

    # SEARCHING
    ("Searching", "O(n)", """
public class Main {
    public static int linearSearch(int[] arr, int target) {
        for (int i = 0; i < arr.length; i++) {
            if (arr[i] == target) return i;
        }
        return -1;
    }
}
"""),
    ("Searching", "O(log n)", """
public class Main {
    public static int binarySearch(int[] arr, int target) {
        int left = 0;
        int right = arr.length - 1;
        while (left <= right) {
            int mid = left + (right - left) / 2;
            if (arr[mid] == target) return mid;
            if (arr[mid] < target) left = mid + 1;
            else right = mid - 1;
        }
        return -1;
    }
}
"""),

    # TWO POINTER
    ("Two Pointer", "O(n)", """
public class Main {
    public static boolean pairSum(int[] arr, int target) {
        int left = 0;
        int right = arr.length - 1;
        while (left < right) {
            int sum = arr[left] + arr[right];
            if (sum == target) return true;
            if (sum < target) left++;
            else right--;
        }
        return false;
    }
}
"""),
    ("Two Pointer", "O(n)", """
public class Main {
    public static int removeDuplicates(int[] arr) {
        if (arr.length == 0) return 0;
        int slow = 0;
        for (int fast = 1; fast < arr.length; fast++) {
            if (arr[fast] != arr[slow]) {
                slow++;
                arr[slow] = arr[fast];
            }
        }
        return slow + 1;
    }
}
"""),

    # SLIDING WINDOW
    ("Sliding Window", "O(n)", """
public class Main {
    public static int maxWindowSum(int[] arr, int k) {
        int sum = 0;
        for (int i = 0; i < k; i++) sum += arr[i];
        int best = sum;
        for (int i = k; i < arr.length; i++) {
            sum += arr[i] - arr[i - k];
            best = Math.max(best, sum);
        }
        return best;
    }
}
"""),
    ("Sliding Window", "O(n)", """
import java.util.HashSet;

public class Main {
    public static int longestUnique(String s) {
        HashSet<Character> set = new HashSet<>();
        int left = 0;
        int best = 0;
        for (int right = 0; right < s.length(); right++) {
            while (set.contains(s.charAt(right))) {
                set.remove(s.charAt(left++));
            }
            set.add(s.charAt(right));
            best = Math.max(best, right - left + 1);
        }
        return best;
    }
}
"""),

    # STACK
    ("Stack", "O(n)", """
import java.util.Stack;

public class Main {
    public static boolean validParentheses(String s) {
        Stack<Character> stack = new Stack<>();
        for (char c : s.toCharArray()) {
            if (c == '(') stack.push(c);
            else if (c == ')') {
                if (stack.empty()) return false;
                stack.pop();
            }
        }
        return stack.empty();
    }
}
"""),
    ("Stack", "O(n)", """
import java.util.Stack;

public class Main {
    public static int[] nextGreater(int[] arr) {
        int[] result = new int[arr.length];
        Stack<Integer> stack = new Stack<>();
        for (int i = arr.length - 1; i >= 0; i--) {
            while (!stack.empty() && stack.peek() <= arr[i]) stack.pop();
            result[i] = stack.empty() ? -1 : stack.peek();
            stack.push(arr[i]);
        }
        return result;
    }
}
"""),

    # QUEUE
    ("Queue", "O(n)", """
import java.util.LinkedList;
import java.util.Queue;

public class Main {
    public static int processQueue(int[] arr) {
        Queue<Integer> q = new LinkedList<>();
        for (int x : arr) q.add(x);
        int sum = 0;
        while (!q.isEmpty()) sum += q.remove();
        return sum;
    }
}
"""),
    ("Queue", "O(n)", """
import java.util.LinkedList;
import java.util.Queue;

public class Main {
    public static void generateBinary(int n) {
        Queue<String> q = new LinkedList<>();
        q.add("1");
        for (int i = 0; i < n; i++) {
            String current = q.remove();
            q.add(current + "0");
            q.add(current + "1");
        }
    }
}
"""),

    # LINKED LIST
    ("Linked List", "O(n)", """
public class Main {
    static class Node {
        int data;
        Node next;
        Node(int data) { this.data = data; }
    }

    public static Node reverse(Node head) {
        Node prev = null;
        Node current = head;
        while (current != null) {
            Node next = current.next;
            current.next = prev;
            prev = current;
            current = next;
        }
        return prev;
    }
}
"""),
    ("Linked List", "O(n)", """
public class Main {
    static class Node {
        int data;
        Node next;
    }

    public static boolean hasCycle(Node head) {
        Node slow = head;
        Node fast = head;
        while (fast != null && fast.next != null) {
            slow = slow.next;
            fast = fast.next.next;
            if (slow == fast) return true;
        }
        return false;
    }
}
"""),

    # TREE
    ("Tree", "O(n)", """
public class Main {
    static class Node {
        int data;
        Node left, right;
    }

    public static void inorder(Node root) {
        if (root == null) return;
        inorder(root.left);
        System.out.println(root.data);
        inorder(root.right);
    }
}
"""),
    ("Tree", "O(n)", """
public class Main {
    static class Node {
        int data;
        Node left, right;
    }

    public static int height(Node root) {
        if (root == null) return 0;
        return 1 + Math.max(height(root.left), height(root.right));
    }
}
"""),

    # GRAPH
    ("Graph", "O(V+E)", """
import java.util.*;

public class Main {
    public static void dfs(int node, List<List<Integer>> graph,
                           boolean[] visited) {
        visited[node] = true;
        for (int next : graph.get(node)) {
            if (!visited[next]) dfs(next, graph, visited);
        }
    }
}
"""),
    ("Graph", "O(V+E)", """
import java.util.*;

public class Main {
    public static void bfs(int start, List<List<Integer>> graph) {
        boolean[] visited = new boolean[graph.size()];
        Queue<Integer> q = new LinkedList<>();
        visited[start] = true;
        q.add(start);
        while (!q.isEmpty()) {
            int node = q.remove();
            for (int next : graph.get(node)) {
                if (!visited[next]) {
                    visited[next] = true;
                    q.add(next);
                }
            }
        }
    }
}
"""),

    # GREEDY
    ("Greedy", "O(n log n)", """
import java.util.Arrays;

public class Main {
    public static void sortActivities(int[][] activities) {
        Arrays.sort(activities,
            (a, b) -> Integer.compare(a[1], b[1]));
    }
}
"""),
    ("Greedy", "O(n log n)", """
import java.util.Arrays;

public class Main {
    public static double fractionalKnapsack(int[] weight,
                                            int[] value, int capacity) {
        Integer[] ids = new Integer[weight.length];
        for (int i = 0; i < ids.length; i++) ids[i] = i;
        Arrays.sort(ids, (a, b) ->
            Double.compare((double)value[b] / weight[b],
                           (double)value[a] / weight[a]));
        double total = 0;
        for (int id : ids) {
            if (capacity == 0) break;
            int take = Math.min(capacity, weight[id]);
            total += (double) take * value[id] / weight[id];
            capacity -= take;
        }
        return total;
    }
}
"""),

    # DYNAMIC PROGRAMMING
    ("Dynamic Programming", "O(n)", """
public class Main {
    public static int fibonacci(int n) {
        if (n <= 1) return n;
        int a = 0, b = 1;
        for (int i = 2; i <= n; i++) {
            int c = a + b;
            a = b;
            b = c;
        }
        return b;
    }
}
"""),
    ("Dynamic Programming", "O(nC)", """
public class Main {
    public static int knapsack(int[] w, int[] v, int capacity) {
        int n = w.length;
        int[][] dp = new int[n + 1][capacity + 1];
        for (int i = 1; i <= n; i++) {
            for (int c = 0; c <= capacity; c++) {
                dp[i][c] = dp[i - 1][c];
                if (w[i - 1] <= c) {
                    dp[i][c] = Math.max(dp[i][c],
                        v[i - 1] + dp[i - 1][c - w[i - 1]]);
                }
            }
        }
        return dp[n][capacity];
    }
}
"""),

    # HASHING
    ("Hashing", "O(n)", """
import java.util.HashMap;
import java.util.Map;

public class Main {
    public static Map<Integer, Integer> frequencies(int[] arr) {
        Map<Integer, Integer> map = new HashMap<>();
        for (int x : arr) map.put(x, map.getOrDefault(x, 0) + 1);
        return map;
    }
}
"""),
    ("Hashing", "O(n)", """
import java.util.HashMap;
import java.util.Map;

public class Main {
    public static int[] twoSum(int[] arr, int target) {
        Map<Integer, Integer> map = new HashMap<>();
        for (int i = 0; i < arr.length; i++) {
            int needed = target - arr[i];
            if (map.containsKey(needed))
                return new int[]{map.get(needed), i};
            map.put(arr[i], i);
        }
        return new int[]{-1, -1};
    }
}
"""),

    # RECURSION
    ("Recursion", "O(n)", """
public class Main {
    public static int factorial(int n) {
        if (n <= 1) return 1;
        return n * factorial(n - 1);
    }
}
"""),
    ("Recursion", "O(log n)", """
public class Main {
    public static int binarySearch(int[] arr, int left,
                                   int right, int target) {
        if (left > right) return -1;
        int mid = left + (right - left) / 2;
        if (arr[mid] == target) return mid;
        if (arr[mid] < target)
            return binarySearch(arr, mid + 1, right, target);
        return binarySearch(arr, left, mid - 1, target);
    }
}
""")
]


CPP_SAMPLES = [
    # ARRAY
    ("Array", "O(n)", """
#include <vector>
using namespace std;
int findMax(vector<int>& arr) {
    int maximum = arr[0];
    for (int x : arr) {
        if (x > maximum) maximum = x;
    }
    return maximum;
}
"""),
    ("Array", "O(n)", """
#include <vector>
#include <algorithm>
using namespace std;
void reverseArray(vector<int>& arr) {
    int left = 0, right = (int)arr.size() - 1;
    while (left < right) {
        swap(arr[left], arr[right]);
        left++;
        right--;
    }
}
"""),

    # STRING
    ("String", "O(n)", """
#include <string>
using namespace std;
bool palindrome(string s) {
    int left = 0, right = (int)s.size() - 1;
    while (left < right) {
        if (s[left] != s[right]) return false;
        left++;
        right--;
    }
    return true;
}
"""),
    ("String", "O(n)", """
#include <string>
using namespace std;
int countVowels(string s) {
    int count = 0;
    for (char c : s) {
        if (c == 'a' || c == 'e' || c == 'i' ||
            c == 'o' || c == 'u') count++;
    }
    return count;
}
"""),

    # SORTING
    ("Sorting", "O(n^2)", """
#include <vector>
using namespace std;
void bubbleSort(vector<int>& a) {
    for (int i = 0; i < (int)a.size(); i++) {
        for (int j = 0; j < (int)a.size() - i - 1; j++) {
            if (a[j] > a[j + 1]) swap(a[j], a[j + 1]);
        }
    }
}
"""),
    ("Sorting", "O(n log n)", """
#include <vector>
#include <algorithm>
using namespace std;
void mergeSort(vector<int>& a) {
    sort(a.begin(), a.end());
}
"""),

    # SEARCHING
    ("Searching", "O(n)", """
#include <vector>
using namespace std;
int linearSearch(vector<int>& a, int target) {
    for (int i = 0; i < (int)a.size(); i++)
        if (a[i] == target) return i;
    return -1;
}
"""),
    ("Searching", "O(log n)", """
#include <vector>
using namespace std;
int binarySearch(vector<int>& a, int target) {
    int left = 0, right = (int)a.size() - 1;
    while (left <= right) {
        int mid = left + (right - left) / 2;
        if (a[mid] == target) return mid;
        if (a[mid] < target) left = mid + 1;
        else right = mid - 1;
    }
    return -1;
}
"""),

    # TWO POINTER
    ("Two Pointer", "O(n)", """
#include <vector>
using namespace std;
bool pairSum(vector<int>& a, int target) {
    int left = 0, right = (int)a.size() - 1;
    while (left < right) {
        int sum = a[left] + a[right];
        if (sum == target) return true;
        if (sum < target) left++;
        else right--;
    }
    return false;
}
"""),
    ("Two Pointer", "O(n)", """
#include <vector>
using namespace std;
int removeDuplicates(vector<int>& a) {
    if (a.empty()) return 0;
    int slow = 0;
    for (int fast = 1; fast < (int)a.size(); fast++) {
        if (a[fast] != a[slow]) a[++slow] = a[fast];
    }
    return slow + 1;
}
"""),

    # SLIDING WINDOW
    ("Sliding Window", "O(n)", """
#include <vector>
#include <algorithm>
using namespace std;
int maxWindowSum(vector<int>& a, int k) {
    int sum = 0;
    for (int i = 0; i < k; i++) sum += a[i];
    int best = sum;
    for (int i = k; i < (int)a.size(); i++) {
        sum += a[i] - a[i - k];
        best = max(best, sum);
    }
    return best;
}
"""),
    ("Sliding Window", "O(n)", """
#include <string>
#include <unordered_set>
#include <algorithm>
using namespace std;
int longestUnique(string s) {
    unordered_set<char> seen;
    int left = 0, best = 0;
    for (int right = 0; right < (int)s.size(); right++) {
        while (seen.count(s[right])) seen.erase(s[left++]);
        seen.insert(s[right]);
        best = max(best, right - left + 1);
    }
    return best;
}
"""),

    # STACK
    ("Stack", "O(n)", """
#include <stack>
#include <string>
using namespace std;
bool validParentheses(string s) {
    stack<char> st;
    for (char c : s) {
        if (c == '(') st.push(c);
        else if (c == ')') {
            if (st.empty()) return false;
            st.pop();
        }
    }
    return st.empty();
}
"""),
    ("Stack", "O(n)", """
#include <vector>
#include <stack>
using namespace std;
vector<int> nextGreater(vector<int>& a) {
    vector<int> result(a.size());
    stack<int> st;
    for (int i = (int)a.size() - 1; i >= 0; i--) {
        while (!st.empty() && st.top() <= a[i]) st.pop();
        result[i] = st.empty() ? -1 : st.top();
        st.push(a[i]);
    }
    return result;
}
"""),

    # QUEUE
    ("Queue", "O(n)", """
#include <queue>
#include <vector>
using namespace std;
int processQueue(vector<int>& a) {
    queue<int> q;
    for (int x : a) q.push(x);
    int sum = 0;
    while (!q.empty()) {
        sum += q.front();
        q.pop();
    }
    return sum;
}
"""),
    ("Queue", "O(n)", """
#include <queue>
#include <string>
using namespace std;
void generateBinary(int n) {
    queue<string> q;
    q.push("1");
    for (int i = 0; i < n; i++) {
        string current = q.front();
        q.pop();
        q.push(current + "0");
        q.push(current + "1");
    }
}
"""),

    # LINKED LIST
    ("Linked List", "O(n)", """
struct Node {
    int data;
    Node* next;
};
Node* reverseList(Node* head) {
    Node* prev = nullptr;
    Node* current = head;
    while (current != nullptr) {
        Node* next = current->next;
        current->next = prev;
        prev = current;
        current = next;
    }
    return prev;
}
"""),
    ("Linked List", "O(n)", """
struct Node {
    int data;
    Node* next;
};
bool hasCycle(Node* head) {
    Node* slow = head;
    Node* fast = head;
    while (fast && fast->next) {
        slow = slow->next;
        fast = fast->next->next;
        if (slow == fast) return true;
    }
    return false;
}
"""),

    # TREE
    ("Tree", "O(n)", """
#include <iostream>
using namespace std;
struct Node {
    int data;
    Node* left;
    Node* right;
};
void inorder(Node* root) {
    if (!root) return;
    inorder(root->left);
    cout << root->data;
    inorder(root->right);
}
"""),
    ("Tree", "O(n)", """
#include <algorithm>
using namespace std;
struct Node {
    int data;
    Node* left;
    Node* right;
};
int height(Node* root) {
    if (!root) return 0;
    return 1 + max(height(root->left), height(root->right));
}
"""),

    # GRAPH
    ("Graph", "O(V+E)", """
#include <vector>
using namespace std;
void dfs(int node, vector<vector<int>>& graph,
         vector<bool>& visited) {
    visited[node] = true;
    for (int next : graph[node]) {
        if (!visited[next]) dfs(next, graph, visited);
    }
}
"""),
    ("Graph", "O(V+E)", """
#include <vector>
#include <queue>
using namespace std;
void bfs(int start, vector<vector<int>>& graph) {
    vector<bool> visited(graph.size(), false);
    queue<int> q;
    visited[start] = true;
    q.push(start);
    while (!q.empty()) {
        int node = q.front();
        q.pop();
        for (int next : graph[node]) {
            if (!visited[next]) {
                visited[next] = true;
                q.push(next);
            }
        }
    }
}
"""),

    # GREEDY
    ("Greedy", "O(n log n)", """
#include <vector>
#include <algorithm>
using namespace std;
void sortActivities(vector<pair<int,int>>& activities) {
    sort(activities.begin(), activities.end(),
         [](auto a, auto b) { return a.second < b.second; });
}
"""),
    ("Greedy", "O(n log n)", """
#include <vector>
#include <algorithm>
using namespace std;
double fractionalKnapsack(vector<int>& w, vector<int>& v,
                          int capacity) {
    vector<int> ids(w.size());
    for (int i = 0; i < (int)ids.size(); i++) ids[i] = i;
    sort(ids.begin(), ids.end(), [&](int a, int b) {
        return (double)v[a] / w[a] > (double)v[b] / w[b];
    });
    double total = 0;
    for (int id : ids) {
        if (capacity == 0) break;
        int take = min(capacity, w[id]);
        total += (double)take * v[id] / w[id];
        capacity -= take;
    }
    return total;
}
"""),

    # DYNAMIC PROGRAMMING
    ("Dynamic Programming", "O(n)", """
#include <vector>
using namespace std;
int fibonacci(int n) {
    if (n <= 1) return n;
    int a = 0, b = 1;
    for (int i = 2; i <= n; i++) {
        int c = a + b;
        a = b;
        b = c;
    }
    return b;
}
"""),
    ("Dynamic Programming", "O(nC)", """
#include <vector>
#include <algorithm>
using namespace std;
int knapsack(vector<int>& w, vector<int>& v, int capacity) {
    int n = w.size();
    vector<vector<int>> dp(n + 1, vector<int>(capacity + 1, 0));
    for (int i = 1; i <= n; i++) {
        for (int c = 0; c <= capacity; c++) {
            dp[i][c] = dp[i - 1][c];
            if (w[i - 1] <= c)
                dp[i][c] = max(dp[i][c],
                    v[i - 1] + dp[i - 1][c - w[i - 1]]);
        }
    }
    return dp[n][capacity];
}
"""),

    # HASHING
    ("Hashing", "O(n)", """
#include <unordered_map>
#include <vector>
using namespace std;
unordered_map<int,int> frequencies(vector<int>& a) {
    unordered_map<int,int> freq;
    for (int x : a) freq[x]++;
    return freq;
}
"""),
    ("Hashing", "O(n)", """
#include <unordered_map>
#include <vector>
using namespace std;
vector<int> twoSum(vector<int>& a, int target) {
    unordered_map<int,int> seen;
    for (int i = 0; i < (int)a.size(); i++) {
        int needed = target - a[i];
        if (seen.count(needed)) return {seen[needed], i};
        seen[a[i]] = i;
    }
    return {-1, -1};
}
"""),

    # RECURSION
    ("Recursion", "O(n)", """
int factorial(int n) {
    if (n <= 1) return 1;
    return n * factorial(n - 1);
}
"""),
    ("Recursion", "O(log n)", """
#include <vector>
using namespace std;
int binarySearch(vector<int>& a, int left, int right, int target) {
    if (left > right) return -1;
    int mid = left + (right - left) / 2;
    if (a[mid] == target) return mid;
    if (a[mid] < target)
        return binarySearch(a, mid + 1, right, target);
    return binarySearch(a, left, mid - 1, target);
}
""")
]


def make_hash(code):
    normalized = "\n".join(
        line.rstrip() for line in code.strip().splitlines()
    )
    return hashlib.sha256(normalized.encode("utf-8")).hexdigest()


def validate_sample(code, language):
    result = parse_code(code, language)
    if result.get("has_error"):
        return False, result.get("syntax_errors", [])
    return True, []


def load_existing_python():
    if not os.path.exists(PYTHON_DATASET):
        raise FileNotFoundError(
            "Existing Python dataset not found: " + PYTHON_DATASET
        )

    rows = []
    with open(PYTHON_DATASET, "r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row["language"].lower() == "python":
                rows.append({
                    "sample_id": row["sample_id"],
                    "language": "python",
                    "code": row["code"],
                    "algorithm_category": row["algorithm_category"],
                    "time_complexity": row["time_complexity"],
                    "code_hash": row.get("code_hash") or make_hash(row["code"])
                })
    return rows


def generate_rows(samples, language):
    rows = []
    rejected = []

    for index, (category, complexity, code) in enumerate(samples, start=1):
        valid, errors = validate_sample(code, language)

        if not valid:
            rejected.append((language, category, errors))
            continue

        rows.append({
            "sample_id": f"{language}_{index:03d}",
            "language": language,
            "code": code.strip(),
            "algorithm_category": category,
            "time_complexity": complexity,
            "code_hash": make_hash(code)
        })

    return rows, rejected


def main():
    python_rows = load_existing_python()

    java_rows, java_rejected = generate_rows(JAVA_SAMPLES, "java")
    cpp_rows, cpp_rejected = generate_rows(CPP_SAMPLES, "cpp")

    all_rows = python_rows + java_rows + cpp_rows

    # Duplicate audit across all languages.
    seen = set()
    unique_rows = []
    duplicates = []

    for row in all_rows:
        key = row["code_hash"]
        if key in seen:
            duplicates.append(row)
            continue
        seen.add(key)
        unique_rows.append(row)

    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=COLUMNS)
        writer.writeheader()
        writer.writerows(unique_rows)

    rejected = java_rejected + cpp_rejected

    print("\n" + "=" * 55)
    print("CODEMENTOR MULTILINGUAL DATASET REPORT")
    print("=" * 55)
    print("Python samples loaded :", len(python_rows))
    print("Java samples valid    :", len(java_rows))
    print("C++ samples valid     :", len(cpp_rows))
    print("Rejected samples      :", len(rejected))
    print("Duplicate samples     :", len(duplicates))
    print("Final unique samples  :", len(unique_rows))

    print("\nLANGUAGE DISTRIBUTION")
    for language, count in sorted(
        Counter(row["language"] for row in unique_rows).items()
    ):
        print(f"{language:10s}: {count}")

    print("\nCATEGORY DISTRIBUTION")
    for category, count in sorted(
        Counter(row["algorithm_category"] for row in unique_rows).items()
    ):
        print(f"{category:25s}: {count}")

    if rejected:
        print("\nREJECTED SAMPLES")
        for language, category, errors in rejected:
            print(language, category, errors)

    print("\nDataset saved to:", os.path.abspath(OUTPUT_FILE))


if __name__ == "__main__":
    main()