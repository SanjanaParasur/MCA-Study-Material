class Node:
    def __init__(self, data):
        self.data=data
        self.left=None
        self.right=None

class BST:
    def __init__(self):
        self.root=None

    def insert(self ,data):
        new_node=Node(data)
        if self.root is None:
            self.root=new_node
            return

        else:
            curr=self.root
            while True:
                if new_node.data < curr.data:
                    if curr.left is None:
                        curr.left=new_node
                        return
                    else:
                        curr=curr.left

                else:
                    if curr.right is None:
                        curr.right=new_node
                        return
                    else:
                        curr=curr.right

    def inorder(self, root):
        if root is not None:
            self.inorder(root.left)
            print(root.data, end=" ")
            self.inorder(root.right)

b1=BST()
b1.insert(10)
b1.insert(2)
b1.insert(30)
b1.insert(55)
b1.insert(90)

b1.inorder(b1.root)

                        

        