class Node:
    def __init__(self,val):
        self.left=None
        self.data=val
        self.right=None

class Tree:
    def __init__(self):
        self.root=None

    def insert(self,newnode):
        if self.root is None:
            self.root=newnode
        else:
            temp=self.root
            while True:
                if newnode.data<temp.data:
                    if temp.left is None:
                        temp.left=newnode
                        return
                    else:
                        temp=temp.left
                else:
                    if temp.right is None:
                        temp.right=newnode
                        return
                    else:
                        temp=temp.right


    def delete(self,rt,val):
        if rt<val:
            rt.left=self.delete_node(rt.left,val)
        elif val>rt:
            rt.right=self.delete(rt.right,val)
        else:
            if rt.left is None:
                return rt.right
            if rt.right is None:
                return rt.left

            succ=self.get_succ(rt)
            rt.data=succ.data
            rt.right=self.delete(rt.right,succ.data)


    def get_succ(self,temp):
        temp=temp.right
        while temp.left is not None:
            temp=temp.left
        return temp

    def search(self,key):
        temp=self.root
        while temp:
            if temp.data==key:
                return True
            else:
                if key<temp.data:
                    temp=temp.left
                else:
                    temp=temp.right

        return False

    def inorder(self,rt):
        if rt is None:
            return
        else:
            self.inorder(rt.left)
            print(rt.data,end=" ")
            self.inorder(rt.right)

    def preorder(self,rt):
            if rt is None:
                return
            else:
                print(rt.data,end=" ")
                self.preorder(rt.left)
                self.preorder(rt.right)    

    def postorder(self,rt):
                if rt is None:
                    return
                else:
                    self.postorder(rt.left)
                    self.postorder(rt.right)
                    print(rt.data,end=" ")

b1=Tree()
b1.insert(Node(100))
b1.insert(Node(10))
b1.insert(Node(450))
b1.insert(Node(0))
b1.insert(Node(65))
b1.insert(Node(300))
print("\nInorder: ")
b1.inorder(b1.root)

print("\nPreorder: ")
b1.preorder(b1.root)

print("\nPostorder: ")
b1.postorder(b1.root)

if b1.search(0):
    print("\n found the node")
else:
    print("\n not found the node")