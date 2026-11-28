class Node:
    def __init__(self,val):
        self.data=val
        self.next=None

class CLL:
    def __init__(self):
        self.head=None

    def append(self,newnode):
        if self.head is None:
            self.head=newnode
            newnode.next=self.head

        else:
            temp=self.head
            while temp.next!=self.head:
                temp=temp.next

            temp.next=newnode
            newnode.next=self.head

    def display(self):
        temp=self.head
        while True:
            print(temp.data, end=" ")
            temp=temp.next

            if temp==self.head:
                break
        print()

    def delete(self,del_val):
        if self.head==del_val:
            temp=self.head
            while temp.next!=self.head:
                temp=temp.next

            self.head=self.head.next
            temp.next=self.head
            return

        else:
            temp=self.head
            prev=None
            while True:
                if temp.data==del_val:
                    break
                else:
                    temp=temp.next
                    
        
cll=CLL()
cll.append(Node(10))
cll.append(Node(20))
cll.append(Node(30))
cll.append(Node(40))
cll.append(Node(50))
cll.display()