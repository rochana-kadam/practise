# create display delete insert

class Node:
    def __init__(self,val):
        self.prev=None
        self.data=val
        self.next=None

class DLL:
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
            newnode.prev=temp

    def display(self):
        temp=self.head
        while temp:
            prev_val=temp.prev.data if temp.prev else None
            next_val=temp.next.data if temp.next else None
            print(f"{prev_val}  | {temp.data}  | {next_val}")
            temp=temp.next
        print()

    def delete(self,del_val):
        if self.head.data==del_val:
            self.head=self.head.next
            self.head.prev=None

        else:
            temp=self.head
            while temp:
                if temp.data==del_val:
                    break
                else:
                    temp=temp.next

            if temp is None:
                print("value not found")
                return
                
            temp.prev.next=temp.next
            if temp.next:
                temp.next.prev=temp.prev
            temp=None

    def insert(self,insert_node,pos):
        if pos==1:
            insert_node.next=self.head
            self.head.prev=insert_node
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
            insert_node.prev=temp

            if temp.next:
                 temp.next.prev=insert_node
            temp.next=insert_node


dll=DLL()
dll.append(Node(10))
dll.append(Node(20))
dll.append(Node(30))
dll.append(Node(40))
dll.append(Node(50))
dll.display()

# dll.delete(50)
# dll.display()

dll.insert(Node(100),6)
dll.display()