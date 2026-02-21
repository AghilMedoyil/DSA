class BST:
    def __init__(self,data):
        self.key = data
        self.lchild = None
        self.rchild = None

    def insert(self,data):
        if self.key > data:
            if self.lchild:
                self.lchild.insert(data)
            else:
                self.lchild = BST(data)
        else:
            if self.rchild:
                self.rchild.insert(data)
            else:
                self.rchild = BST(data)

    def inorder(self):
        if self.lchild:
            self.lchild.inorder()
        print(self.key,end=" ")
        if self.rchild:
            self.rchild.inorder()
    
    def preorder(self):
        print(self.key,end=" ")
        if self.lchild:
            self.lchild.inorder()
        if self.rchild:
            self.rchild.inorder()

    def postorder(self):
        if self.lchild:
            self.lchild.inorder()
        if self.rchild:
            self.rchild.inorder()
        print(self.key,end=" ")

    

node = BST(10)
node.insert(4)
node.insert(43)

node.insert(3)
node.insert(14)
node.insert(9)
print("The inorder traversal are:")
node.inorder()
print("\n The preorder traversal are:")
node.preorder()
print("\n The postorder traversal are:")
node.postorder()


