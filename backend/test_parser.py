from tree_sitter import Language, Parser
import tree_sitter_python


# Create Python language
PYTHON_LANGUAGE = Language(tree_sitter_python.language())

# Create parser
parser = Parser(PYTHON_LANGUAGE)


# Sample Python code
code = """
def calculate_sum(arr):
    total = 0

    for i in range(len(arr)):
        total += arr[i]

    return total
"""


# Convert code to bytes
source_code = code.encode("utf-8")

# Parse the source code
tree = parser.parse(source_code)

# Get root node
root_node = tree.root_node


print("=" * 60)
print("CODEMENTOR - TREE-SITTER PARSER TEST")
print("=" * 60)

print("\nSOURCE CODE:")
print(code)

print("TREE STRUCTURE:")
print(root_node)

print("\nROOT NODE TYPE:")
print(root_node.type)

print("\nCHILD NODES:")
for child in root_node.children:
    print(f"  - {child.type}")

print("\nPARSING SUCCESSFUL!")
print("=" * 60)