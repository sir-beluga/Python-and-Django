# thislist = ["orange", "mango", "kiwi", "pineapple", "banana"]
# thislist.sort()
# print(thislist)

# thisNumber=[1,43,4,7,2,9,5]
# thisNumber.sort()
# print(thisNumber)

# fruits = ["orange", "mango", "kiwi", "pineapple", "banana"]
# fruits.sort(reverse=True)
# print(fruits)

def myFunc(n):
  return abs(n-50)

this=[56,67,45,78,69]
this.sort(key=myFunc)
print(this)

#case insensitive sort

thislist = ["banana", "Orange", "Kiwi", "cherry"]
thislist.reverse()
print(thislist)
# thislist.sort(key=str.upper)
# print(thislist)