""""Lambda with Built-in Functions
Lambda functions are commonly used with built-in 
functions like map(), filter(), and sorted()."""
a=[1,2,3,4,5]
# x=list(map(lambda x:x*2, a))
# print(x)

""""Using Lambda with map()
The map() function applies a function 
to every item in an iterable:"""

list1=[1,2,3,4,5]
power=list(map(lambda a:a*a,list1))
print(power)

tup1=(1,2,3,4,5)
x=list(map(lambda x:x+1,tup1))
print(x)


"""Using Lambda with filter()
The filter() function creates a list of
 items for which a function returns True:"""

setN=(1,2,3,4,5,6,7,8,9)
result=tuple(filter(lambda X:X%2 !=0,setN))
print(result)
even=tuple(filter(lambda n:n%2==0,setN))

print(list(even))

"""Using Lambda with sorted()
The sorted() function can use a 
lambda as a key for custom sorting:"""

values=[3,5,1,2,4]
print(sorted(values))

people=(("Alice",30),("Bob",25),("Anthony",24))
sorted_by_age=sorted(people, key=lambda p:p[1])
print(sorted_by_age)



Students=(('Nikesh',17),("Kaushal",23),("UNish",20))
Students_age=sorted(Students,key=lambda n:n[1])
print(Students_age)

words=('banana','apple','cherry','strawberry','chipus')
print(sorted(words,key=len))



more=(('bankai',10),('Sharingan',8),('Haki',5))
compare=sorted(more,key=lambda c:c[1])
print(compare)


fruits=['apple','banana','cherry','ichigo','jackfruit']
fruits_sorted=sorted(fruits,key=lambda x:len(x))
print(fruits_sorted)