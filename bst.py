class Node:
    def __init__(self, data):
        self.data = data
        self.data = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    # Insert
    def insert(self, root, key):
        if root is None:
            return Node(key)

        if key < root.data:
            root.left = self.insert(root.left, key)
        elif key > root.data:
            root.right = self.insert(root.right, key)

        return root

    # search
    def search(self, root, key):
        if root is None:
            return False

        if root.data == key:
            return True

        if key < root.data:
            return self.search(root.left, key)

        return self.search(root.right, key)

    # Inorder traversal
    def inorder(self,root):
        if root:
           print .inorder(root.left)
           print(root.data, end=" ")
           self.inorder(root.right)

    # Preorder Traversal
    def preorder(self,root):
        if root:
            print(root.data, end=" ")
            self.preorder(root.left)
            self.preorder(root.right)

    # # Postored Trversal
    def postorder(self, root):
        if root:
            self.postored(root.left)
            self.postorder(root.right)
            print(root.data, end=" ")

    # Find Minimum
    def find_min(self, root) 
    while root.left:
        root =root.left:
    return root

    # Find Maximum
    def find_max(self, root):
        while root.right:
            root = root.right
        return root
        
                       















