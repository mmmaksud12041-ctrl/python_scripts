# Python_5.py

#!/usr/bin/env python
# coding: utf-8

# In[4]:


#OOPS
# Define a product class with default class-level attributes
class product:
    name = ""
    price = 0 
    category = ""

#OBJECT1
# Instantiate first product and assign instance attributes
product1 = product()
product1.name = 'Laptop'
product1.price = 45000
product1.category = "Electronics"

#OBJECT2
# Instantiate second product and assign instance attributes
product2 = product()
product2.name = "Shoes"
product2.price = 500
product2.category = "Fashion"

#PRINT PRODUCT1 DETAILS
print("Product 1")
print("Name:",product1.name)
print("Price:",product1.price)
print("Category:",product1.category)
print('-------------------------')
#PRINT PRODUCT2 DETAILS
print("Product 2")
print("Name:",product2.name)
print("Price:",product2.price)
print("Category:",product2.category)



# In[4]:


# Define product template with default attributes
class product:
    name = ""
    price = 0 
    category = ""
# Read how many product entries to collect
no = int(input("Enter the number of products:"))

# Loop to create each product instance, populate attributes, and display details
for i in range(0,no):
    m = product()
    n = input("Enter the product name:")
    p = int(input("Enter the product price:"))
    c = input("Enter the product category:")
    m.name = n
    m.price = p
    m.category = c
    print("---Product Details---")
    print("Name:",n)
    print("Price:",p)
    print("Category:",c)
    print("----------------------")


# In[12]:


#MAIN CLASS
# Base product class initialized with name, price, and category
class product:
    #CONSTRUCTOR
    def __init__(self,name,price,category):
        self.name = name
        self.price = price
        self.category = category
    #METHOD
    # Print basic product attributes
    def show_details(self):
        print("Product Name:",self.name)
        print("Product Price:",self.price)
        print("Product Category:",self.category)

#INHERITANCE
# Subclass representing electronic products with an additional warranty method
class electronic_product(product):

    #METHOD
    def warranty(self):
        print("Warranty : 1 Year")

#OBJECT
# Instantiate base product and inherited electronic_product objects
prod1 = product("Shoes",500,"Fashion")
prod2 = electronic_product("Laptop",45000,"Electronic")

#PRIBT DETAILS
prod1.show_details()
prod2.show_details()
prod2.warranty()


# In[23]:


# Product class with an ID number attribute alongside name, price, and category
class product:
    # Initialize product fields on object creation
    def __init__(self,no,name,price,category):
        self.no = no
        self.name = name
        self.price = price
        self.category = category

    # Display all stored product fields in a formatted block
    def show_details(self):
        print("-----PRODUCT DETAILS-----")
        print("Product No.:",self.no)
        print("Product Name:",self.name)
        print("Product Price:",self.price)
        print("
