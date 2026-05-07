# =========================================================
# DATA STRUCTURES ASSIGNMENT - UNIT 4
# Trees & Graphs
# =========================================================

# =========================================================
# BST NODE CLASS
# =========================================================

class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


# =========================================================
# BINARY SEARCH TREE CLASS
# =========================================================

class BST:

    def __init__(self):
        self.root = None

    # -----------------------------------------------------
    # INSERT FUNCTION
    # -----------------------------------------------------
    def insert(self, key):
        self.root = self._insert(self.root, key)

    def _insert(self, root, key):

        if root is None:
            return Node(key)

        if key < root.key:
            root.left = self._insert(root.left, key)

        elif key > root.key:
            root.right = self._insert(root.right, key)

        return root

    # -----------------------------------------------------
    # SEARCH FUNCTION
    # -----------------------------------------------------
    def search(self, key):
        return self._search(self.root, key)

    def _search(self, root, key):

        if root is None:
            return False

        if root.key == key:
            return True

        if key < root.key:
            return self._search(root.left, key)

        return self._search(root.right, key)

    # -----------------------------------------------------
    # INORDER TRAVERSAL
    # -----------------------------------------------------
    def inorder(self):
        result = []
        self._inorder(self.root, result)
        return result

    def _inorder(self, root, result):

        if root:
            self._inorder(root.left, result)
            result.append(root.key)
            self._inorder(root.right, result)

    # -----------------------------------------------------
    # FIND MINIMUM VALUE NODE
    # -----------------------------------------------------
    def min_value_node(self, node):

        current = node

        while current.left is not None:
            current = current.left

        return current

    # -----------------------------------------------------
    # DELETE FUNCTION
    # -----------------------------------------------------
    def delete(self, key):
        self.root = self._delete(self.root, key)

    def _delete(self, root, key):

        if root is None:
            return root

        # Traverse Tree
        if key < root.key:
            root.left = self._delete(root.left, key)

        elif key > root.key:
            root.right = self._delete(root.right, key)

        else:

            # CASE 1: No Child
            if root.left is None and root.right is None:
                return None

            # CASE 2: One Child
            elif root.left is None:
                return root.right

            elif root.right is None:
                return root.left

            # CASE 3: Two Children
            temp = self.min_value_node(root.right)

            root.key = temp.key

            root.right = self._delete(root.right, temp.key)

        return root


# =========================================================
# GRAPH CLASS
# =========================================================

class Graph:

    def __init__(self):
        self.graph = {}

    # -----------------------------------------------------
    # ADD EDGE
    # -----------------------------------------------------
    def add_edge(self, u, v, weight):

        if u not in self.graph:
            self.graph[u] = []

        self.graph[u].append((v, weight))

    # -----------------------------------------------------
    # PRINT GRAPH
    # -----------------------------------------------------
    def print_graph(self):

        print("\nAdjacency List:")

        for node in self.graph:
            print(f"{node} -> {self.graph[node]}")

    # -----------------------------------------------------
    # BFS TRAVERSAL
    # -----------------------------------------------------
    def bfs(self, start):

        visited = set()

        queue = [start]

        visited.add(start)

        print("\nBFS Traversal:")

        while queue:

            node = queue.pop(0)

            print(node, end=" ")

            for neighbor, weight in self.graph.get(node, []):

                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)

        print()

    # -----------------------------------------------------
    # DFS TRAVERSAL
    # -----------------------------------------------------
    def dfs(self, start):

        visited = set()

        print("\nDFS Traversal:")

        self._dfs(start, visited)

        print()

    def _dfs(self, node, visited):

        visited.add(node)

        print(node, end=" ")

        for neighbor, weight in self.graph.get(node, []):

            if neighbor not in visited:
                self._dfs(neighbor, visited)


# =========================================================
# MAIN PROGRAM
# =========================================================

def main():

    print("=" * 60)
    print("BINARY SEARCH TREE OPERATIONS")
    print("=" * 60)

    bst = BST()

    # -----------------------------------------------------
    # INSERT NODES
    # -----------------------------------------------------
    values = [50, 30, 70, 20, 40, 60, 80]

    print("\nInserting Nodes:")
    print(values)

    for value in values:
        bst.insert(value)

    # -----------------------------------------------------
    # INORDER TRAVERSAL
    # -----------------------------------------------------
    print("\nInorder Traversal:")
    print(bst.inorder())

    # -----------------------------------------------------
    # SEARCH TEST
    # -----------------------------------------------------
    print("\nSearch Operations:")

    print("Search 20:", bst.search(20))

    print("Search 90:", bst.search(90))

    # -----------------------------------------------------
    # DELETE LEAF NODE
    # -----------------------------------------------------
    print("\nDelete Leaf Node: 20")

    bst.delete(20)

    print("Inorder After Deleting 20:")
    print(bst.inorder())

    # -----------------------------------------------------
    # DELETE NODE WITH ONE CHILD
    # -----------------------------------------------------
    print("\nInsert 65")

    bst.insert(65)

    print("Inorder After Inserting 65:")
    print(bst.inorder())

    print("\nDelete Node With One Child: 60")

    bst.delete(60)

    print("Inorder After Deleting 60:")
    print(bst.inorder())

    # -----------------------------------------------------
    # DELETE NODE WITH TWO CHILDREN
    # -----------------------------------------------------
    print("\nDelete Node With Two Children: 30")

    bst.delete(30)

    print("Inorder After Deleting 30:")
    print(bst.inorder())

    # =====================================================
    # GRAPH OPERATIONS
    # =====================================================

    print("\n")
    print("=" * 60)
    print("GRAPH OPERATIONS")
    print("=" * 60)

    graph = Graph()

    # -----------------------------------------------------
    # ADD EDGES
    # -----------------------------------------------------

    graph.add_edge('A', 'B', 2)
    graph.add_edge('A', 'C', 4)

    graph.add_edge('B', 'D', 7)
    graph.add_edge('B', 'E', 3)

    graph.add_edge('C', 'E', 1)
    graph.add_edge('C', 'F', 8)

    graph.add_edge('D', 'F', 5)

    graph.add_edge('E', 'D', 2)
    graph.add_edge('E', 'F', 6)

    # -----------------------------------------------------
    # PRINT GRAPH
    # -----------------------------------------------------

    graph.print_graph()

    # -----------------------------------------------------
    # BFS
    # -----------------------------------------------------

    graph.bfs('A')

    # -----------------------------------------------------
    # DFS
    # -----------------------------------------------------

    graph.dfs('A')


# =========================================================
# DRIVER CODE
# =========================================================

if __name__ == "__main__":
    main()