class Node:
    def __init__(self,val,pr):
        self.data=val
        self.priority=pr
        self.next=None

class Priority_Queue:
    def __init__(self):
        self.front=self.rear=None

    def enqueue(self,newnode):
        if self.front is None:
            self.front=newnode
            return

        if self.front.priority>newnode.priority:
            newnode.next=self.front
            self.front=newnode
            return
        
        else:
            temp=prev=self.front
            while temp:
                if newnode.priority<temp.priority:
                    break
                else:
                    prev=temp
                    temp=temp.next

            prev.next=newnode
            newnode.next=temp

    def dequeue(self):
        if self.front is None:
            print("queue is empty")
            return
        else:
            temp=self.front
            print("dequeue element: ",temp.data, temp.priority)
            self.front=self.front.next
            temp=None

    def display(self):
        temp=self.front
        while temp:
            print(temp.data,temp.priority, end=" ")
            temp=temp.next
        print()

pq=Priority_Queue()
pq.enqueue(Node(10,3))
pq.enqueue(Node(20,1))
pq.enqueue(Node(30,2))
pq.enqueue(Node(40,1))
pq.enqueue(Node(50,3))
pq.display()

pq.dequeue()
pq.dequeue()
pq.dequeue()
pq.dequeue()
pq.dequeue()
pq.dequeue()