# updating tuples

thistuple = ("apple", "banana", "cherry")
x=list(thistuple)
x.append("pineapple")
thistuple=tuple(x)
print(thistuple)

# adding two tuples

a=('kushal','dinesh')
b=('kiran',)
c=a+b
print(c)

newTup=("apple", "banana", "cherry")
y=list(newTup)
y.remove("apple")
newTup=tuple(y)
print(newTup)

# basically we can perform any operations on tuples as on list by explicitely typecasting

delTuples=(1,2,3,4,5,6)
del delTuples
print(delTuples)

# del keyword deletes the entire tuple and shows error