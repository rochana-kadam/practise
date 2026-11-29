# Develop a Python program to manage patients in a hospital using a Priority Queue
# Requirements:
# 1.	Accept patient ID, patient name and priority
# 2.	Priority 1 represents Critical, 2 represents Serious and 3 represents Normal
# 3.	Patients with higher priority must be treated first
# Write following functions
# 1.	Add Patient (enqueue)
# 2.	Display the next patient to be treated. (display_next)
# 3.	Remove a patient from the queue after treatment. (dequeue)
# 4.	Display all waiting patients in priority order(display_all)


class Node:
    def __init__(self,id,nm,pr):
        self.pid=id
        self.name=nm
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
            temp=self.front
            prev=None
            while temp:
                if temp.priority>newnode.priority:
                    break
                else:
                    prev=temp
                    temp=temp.next
            prev.next=newnode
            newnode.next=temp
            

    def display(self):
        temp=self.front
        while temp:
            print(f"{temp.pid}  {temp.name}    {temp.priority}")
            temp=temp.next
        print()

    def dequeue(self):
        if self.front is None:
            print("no patients")
            return

        temp=self.front
        print(f"patient: {temp.pid}  {temp.name} \ncompleted treatment")
        self.front=self.front.next
        temp=None

pq=Priority_Queue()
pq.enqueue(Node(10,"tina",3))
pq.enqueue(Node(20,"mina",1))
pq.enqueue(Node(30,"raj",2))
pq.enqueue(Node(40,"soham",1))
pq.enqueue(Node(50,"veeraj",3))
pq.display()

pq.dequeue()
pq.dequeue()
pq.dequeue()
pq.dequeue()
pq.dequeue()
pq.dequeue()