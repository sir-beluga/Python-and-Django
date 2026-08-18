myTuple=(1,2,3,4,5)
print(myTuple)

# tuples are ordered and immutable data types we can create tuples without braces

fruits='apple','orange','banana','jackfruit','avocad0','dragonfruit'

# check if item exists 
if "apple" in fruits:
    print("apple is in fruits")
print(type(fruits))

# accessing 

# duplicates are allowed in tuples  

print(fruits[1:4])

for i in fruits:
    print(i)

print(len(fruits))

# creating tuple with just one item

newTup=('names',)
print(type(newTup))

anoTup=("Kushal")
print(type(anoTup))


# empty tuple 

tup=()
print(type(tup))



# another way of creating tuples

Hello=tuple((1,2,3,4,5,6))
print(type(Hello))


import camelcase
c=camelcase.CamelCase()
this="Hello world"
print(c.hump(this))