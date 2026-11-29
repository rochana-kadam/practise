# A supermarket maintains product information using a singly linked list. Each node contains Product ID, 
# Product Name, Quantity, and Price.
# Requirements:
# 1.	Add a new product.
# 2.	Search for a product using Product ID.
# 3.	Update product quantity.
# 4.	Delete a product that is discontinued.
# 5.	Display all products.
# 6.	Find the product with the highest price.
# 7.	Display products whose quantity is below a specified limit.


class Node:
    def __init__(self,id,nm,quan,price):
        self.pid=id
        self.name=nm
        self.quantity=quan
        self.price=price
        self.next=None

class SLL:
    def __init__(self):
        self.head=None

    def add_product(self,newnode):
        if self.head is None:
            self.head=newnode
        else:
            temp=self.head
            while temp.next:
                temp=temp.next
            temp.next=newnode

    def display(self):
        temp=self.head
        while temp:
            print(f"{temp.pid}     {temp.name}       {temp.quantity}      {temp.price}")
            temp=temp.next
        print()

    def search_product(self,sid):
        temp=self.head
        while temp:
            if temp.pid==sid:
                break
            else:
                temp=temp.next

        if temp is None:
            print("product not found\n")
            return
        print(f"product found: {temp.pid}     {temp.name}       {temp.quantity}      {temp.price}\n")

    def update_quantity(self,id,q):
        temp=self.head
        while temp:
            if temp.pid==id:
                break
            else:
                temp=temp.next

        if temp is None:
            print("Product not found")
            return
        temp.quantity=q
        print("updated product quantity")
        print(f"product found: {temp.pid}     {temp.name}       {temp.quantity}      {temp.price}\n")

    def highest_price(self):
        temp=self.head
        hp=0
        while temp:
            if temp.price>hp:
                hp=temp.price
            else:
                temp=temp.next
        print(f"highest price : {hp}")

# Display products whose quantity is below a specified limit.

    def filter_by_limit(self,sq):
        temp=self.head
        print(f"products whose quantity is below {sq}")
        while temp:
            if temp.quantity<sq:
                print(f"{temp.pid}     {temp.name}       {temp.quantity}      {temp.price}")
                temp=temp.next
            else:
                temp=temp.next

        if temp is None:
            print("no product found below the specified quantity")
            return
        
    def delete_product(self,id):
        if self.head.pid==id:
            self.head=self.head.next
            return
        else:
            temp=self.head
            prev=None
            while temp:
                if temp.pid==id:
                    prev.next=temp.next
                else:
                    prev=temp
                    temp=temp.next





sll=SLL()
sll.add_product(Node(101,"pen",2,20))
sll.add_product(Node(102,"pencil",5,15))
sll.add_product(Node(103,"eraser",5,25))
sll.add_product(Node(104,"book",3,100))
sll.add_product(Node(105,"bottle",1,120))
sll.display()

sll.search_product(101)

sll.update_quantity(102,3)

sll.highest_price()

sll.filter_by_limit(4)

print("deleted product 101")
sll.delete_product(101)
sll.display()