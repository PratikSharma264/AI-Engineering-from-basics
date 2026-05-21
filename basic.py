print("Hello")

class Customer:
    def __init__(self, name, product, quantity):
        self.name = name
        self.product = product
        self.quantity = quantity
    
    def display_order(self):
        print(f"Customer Name = {self.name}")
        print(f"Product = {self.product}")
        print(f"Quantity = {self.quantity}")

customer1 = Customer("Ram", "Book" , 2)
customer1.display_order()

class Reception(Customer):
    def __init__(self,name,product,quantity,unit_price):
        super().__init__(name,product,quantity)   #for selected properties Customer.__init__
        self.unit_price = unit_price
        print(self.unit_price)

    def calculate_final_price(self):
        final_price = self.quantity * self.unit_price
        return final_price

    def bill(self):
        print("\nBILL:")
        print(f"Customer Name = {self.name}")
        print(f"Product = {self.product}")
        print(f"Quantity = {self.quantity}")
        print(f"Unit Price = {self.unit_price}")

        print("\nTotal Price = ", self.calculate_final_price())

reception1 = Reception("Ram", "Book" , 2 , 100)
reception1.bill()

name = input("Name = ")
product = input("Product Name = ")
quantity = int(input("Quantity = "))
unit_price = int(input("Unit Price = "))

reception1 = Reception(name, product , quantity , unit_price)
reception1.bill()




class Outer:
  def __init__(self):
    self.name = "\nOuter Class"

  class Inner:
    def __init__(self):
      self.name = "\nInner Class"

    def display(self):
      print("\nThis is the inner class")

outer = Outer()
print(outer.name)

inner = outer.Inner()  #we acces the inner class through the outer class
inner.display()



with open("demofile.txt") as f:
   text = f.read(5)
   line = f.readline()

   print(text)
   print(line)


with open("demofile.txt","a") as f:
   f.write(" This is the newly added line.")
with open("demofile.txt") as f:
   text = f.read()
   print(text)
   
f = open("new_file.txt","w")

import os
if os.path.exists("new_file.txt"):
   os.remove("new_file.txt")
else:
   print("File doesnt exist!")
