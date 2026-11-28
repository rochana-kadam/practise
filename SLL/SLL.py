# create append display delete  insert 
# highest value   concatenate list

class Node:
    def __init__(self,val):
        self.data=val
        self.next=None

class SLL:
    def __init__(self):
        self.head=None

    def append(self,newnode):
        if self.head is None:
            self.head=newnode
        else:
            temp=self.head
            while temp.next:
                temp=temp.next
            temp.next=newnode

    def delete(self,del_val):
        if self.head.data==del_val:
            self.head=self.head.next
        else:
            temp=self.head
            prev=None
            while temp:
                if temp.data==del_val:
                    break
                else:
                    prev=temp
                    temp=temp.next

            if temp is None:
                print("value not found")
                return 
            
            prev.next=temp.next
            temp=None


    def insert(self,insert_node,pos):
        if pos==1:
            insert_node.next=self.head
            self.head=insert_node
        else:
            temp=self.head
            cnt=1
            while temp and cnt<pos-1:
                temp=temp.next
                cnt+=1

            if temp is None:
                print("invalid position")
                return

            insert_node.next=temp.next
            temp.next=insert_node


    def display(self):
        temp=self.head
        while temp:
            print(temp.data, end=" ")
            temp=temp.next
        print()

    def highest_val(self):
        temp=self.head
        highest=0
        while temp:
            if highest<temp.data:
                highest=temp.data
            temp=temp.next

        return highest

    def reverse(self):
        prev=None
        temp=self.head
        while temp:
            nextnode=temp.next
            temp.next=prev
            prev=temp
            temp=nextnode

        self.head=prev

    def concatenate(self):
        temp=self.head
        while temp.next:
            temp=temp.next
        temp.next=sll2.head

sll=SLL()
sll.append(Node(10))
sll.append(Node(20))
sll.append(Node(30))
sll.append(Node(70))
sll.append(Node(50))
sll.display()

# sll.delete(60)
# sll.display()

# sll.insert((Node(100)),7)
# sll.display()

# highest_value=sll.highest_val()
# print("highest value in the list: ",highest_value)

# sll.reverse()
# sll.display()

sll2=SLL()
sll2.append(Node(10))
sll2.append(Node(20))
sll2.append(Node(30))
sll2.display()

sll.concatenate()
sll.display()