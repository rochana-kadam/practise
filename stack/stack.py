class Node:
    def __init__(self,val):
        self.data=val
        self.next=None

class Stack:
    def __init__(self):
        self.top=None

    def isempty(self):
        return self.top is None

    def push(self,newnode):
        newnode.next=self.top
        self.top=newnode

    def pop(self):
        if self.isempty():
            print("stack is empty")
        else:
            temp=self.top
            print(f"{temp.data} is popped")
            self.top=self.top.next
            temp=None

    def display(self):
        temp=self.top
        while temp:
            print(temp.data, end=" ")
            temp=temp.next
        print()

    def reverse(self):
        temp=self.top
        while temp:
            stk2.push(Node(temp.data))
            temp=temp.next




stk=Stack()
stk.push(Node(10))
stk.push(Node(12))
stk.push(Node(30))
stk.push(Node(40))
stk.push(Node(50))
stk.display()
# stk.pop()
# stk.pop()
# stk.display()

stk2=Stack()
stk.reverse()
stk2.display()