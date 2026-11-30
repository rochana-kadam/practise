# Online Examination Result Management- An examination department stores student examination scores in a
#  BST. Each score is inserted as a node.
# Tasks:
# 1.	Insert the following examination scores out of 100 into the BST. 
# 45, 78, 32, 89, 56, 92, 67, 34, 85, 73, 61, 98
# 2.	Display scores in ascending order.
# 3.	Find the highest and lowest scores.
# 4.	Count the number of students scoring above 50.
# 5.	Search for a particular score.
# 6.	Delete the node 67
# 7.	Find the average of all scores.


class Node:
    def __init__(self,marks):
        self.left=None
        self.score=marks
        self.right=None

class Tree:
    def __init__(self):
        self.root=None

    def insert(self,newnode):
        if self.root is None:
            self.root=newnode
            return

        else:
            temp=self.root
            while True:
                if newnode.score<temp.score:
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
        if rt is None:
            return
        if val<rt:
            rt.left=self.delete(rt.left,val)
        if val>rt:
            rt.right=self.delete(rt.right,val)

        else:
            if rt.left is None:
                return rt.right
            if rt.right is None:
                return rt.left

            succ=self.getsuccessor(rt)
            rt.data=succ.data
            rt.right=self.delete(rt.right,succ.data)

    def get_successor(self,temp):
        temp=temp.right
        while temp.left is not None:
            temp=temp.left
        return temp            

