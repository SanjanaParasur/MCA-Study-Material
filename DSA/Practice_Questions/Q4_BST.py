
class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    # Insert score
    def insert(self, root, data):
        if root is None:
            return Node(data)

        if data < root.data:
            root.left = self.insert(root.left, data)
        else:
            root.right = self.insert(root.right, data)

        return root

    # Display scores in ascending order
    def inorder(self, root):
        if root is not None:
            self.inorder(root.left)
            print(root.data, end=" ")
            self.inorder(root.right)

    # Find minimum score
    def minimum(self, root):
        temp = root
        while temp.left is not None:
            temp = temp.left
        return temp.data

    # Find maximum score
    def maximum(self, root):
        temp = root
        while temp.right is not None:
            temp = temp.right
        return temp.data

    # Count scores above 50
    def count_above_50(self, root):
        if root is None:
            return 0

        count = 0
        if root.data > 50:
            count = 1

        return count + self.count_above_50(root.left) + self.count_above_50(root.right)

    # Search score
    def search(self, root, key):
        if root is None:
            return False

        if root.data == key:
            return True
        elif key < root.data:
            return self.search(root.left, key)
        else:
            return self.search(root.right, key)

    # Find smallest value in a subtree
    def find_min(self, root):
        while root.left is not None:
            root = root.left
        return root

    # Delete score
    def delete(self, root, key):
        if root is None:
            return None

        if key < root.data:
            root.left = self.delete(root.left, key)
        elif key > root.data:
            root.right = self.delete(root.right, key)
        else:
            if root.left is None:
                return root.right
            elif root.right is None:
                return root.left

            temp = self.find_min(root.right)
            root.data = temp.data
            root.right = self.delete(root.right, temp.data)

        return root

    # Calculate average score
    def total_and_count(self, root):
        if root is None:
            return 0, 0

        left_total, left_count = self.total_and_count(root.left)
        right_total, right_count = self.total_and_count(root.right)

        total = root.data + left_total + right_total
        count = 1 + left_count + right_count

        return total, count


# Main program
bst = BST()

scores = [45, 78, 32, 89, 56, 92, 67, 34, 85, 73, 61, 98]

for score in scores:
    bst.root = bst.insert(bst.root, score)

print("Scores in Ascending Order:")
bst.inorder(bst.root)

print("\n\nLowest Score:", bst.minimum(bst.root))
print("Highest Score:", bst.maximum(bst.root))

print("Count of Scores Above 50:", bst.count_above_50(bst.root))

print("\nSearching Score 85:")
if bst.search(bst.root, 85):
    print("Score Found")
else:
    print("Score Not Found")

print("\nDeleting Score 67:")
bst.root = bst.delete(bst.root, 67)

print("Scores After Deletion:")
bst.inorder(bst.root)

total, count = bst.total_and_count(bst.root)
average = total / count

print("\n\nAverage Score:", round(average, 2))
