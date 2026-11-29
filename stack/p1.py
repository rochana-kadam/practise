# A railway reservation system maintains recently booked tickets using a stack. 
# The latest booking is cancelled first.
# Requirements:
# 1.	Push a ticket ID whenever a ticket is booked.
# 2.	Display all booked ticket IDs.
# 3.	Cancel the most recently booked ticket.
# 4.	Display the cancelled ticket ID.
# 5.	Search for a particular ticket ID.
# 6.	Display the total number of booked tickets.


class Node:
    def __init__(self,id):
        self.tid=id
        self.next=None

class Stack:
    def __init__(self):
        self.top= None

    def isempty(self):
        return self.top is None

    def push(self,ticket):
        ticket.next=self.top
        self.top=ticket

    def display(self):
        if self.isempty():
            print("stack is empty")
        else:
            temp=self.top
            while temp:
                print(temp.tid)
                temp=temp.next

    def cancel_ticket(self):
        print(f"cancelled ticket id {self.top.tid}")
        self.top=self.top.next

    def search_ticket(self,id):
        temp=self.top
        while temp:
            if temp.tid==id:
                break
            else:
                temp=temp.next
        if temp is None:
            print("tickect not found")
            return
        print(f"ticket {id} found")


    def display_cnt(self):
        cnt=0
        temp=self.top
        while temp:
            cnt+=1
            temp=temp.next
        print(f"the number of tickects booked is {cnt}")

stk=Stack()
stk.push(Node(101))
stk.push(Node(102))
stk.push(Node(103))
stk.push(Node(104))
stk.push(Node(105))

stk.display()

stk.cancel_ticket()

stk.search_ticket(108)

stk.display_cnt()