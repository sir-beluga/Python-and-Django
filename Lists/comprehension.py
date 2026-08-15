fruits = ["apple", "banana", "cherry", "kiwi", "mango","banana"]
newList=[x for x in fruits if 'a' in x]
bzzz=[x if x!="banana" in fruits else "orange" for x in fruits]
print(bzzz)
print(newList)
# for x in fruits:
#     if 'a' in x:
#         newList.append(x)
# print(newList)


names=['nikesh','kushal','unish','kuldeep','paras']

others=[x for x in names if x!="kushal"]
print(others)


newName=[x.upper() for x in names if 'k' in x]
print(newName)

Hello=["x" for x in names]
print(Hello)

# for x in names:
#     if 'k' in x:
#         newName.append(x)
# print(newName)



# ---------------------------------------------
######### BASIC SYNTAX FOR LIST COMPREHENSION
# ---------------------------------------------
# newlist = [expression for item in iterable if condition == True]


numbers=[x for x in range(1,10)]
numbers=[x for x in range(1,11) if x<=5]
print(numbers)