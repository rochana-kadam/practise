class Node:
    def __init__(self,val):
        self.data=val
        self.next=None

class Queue:
    def __init__(self):
        self.front=self.rear=None

    def enqueue(self,newnode):
        if self.rear:
            self.rear.next=newnode
            self.rear=newnode

        else:
            self.front=self.rear=newnode


    def dequeue(self):
        temp=self.front
        print(temp.data)
        self.front=self.front.next

        if self.front is None:
            print("queue is empty")
            self.rear=None
        temp=None

    def display(self):
        temp=self.front
        while temp:
            print(temp.data, end=" ")
            temp=temp.next
        print()

Q=Queue()
Q.enqueue(Node(10))
Q.enqueue(Node(20))
Q.enqueue(Node(30))
Q.enqueue(Node(40))
Q.enqueue(Node(50))
Q.display()