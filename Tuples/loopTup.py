# loop thru tuple
# thisTup=(1,2,3,4,5)
# for i in thisTup:
#     print(i)

#loop through the index numbers

thisTuple='apple','banana','orange'
for i in range(len(thisTuple)):
    print(i,thisTuple[i])

print("----------------------------------------")
print("----------------------------------------")
batches=('39B','40B','41B')

for i in range(len(batches)):
    print(i,batches[i])


print("An example with while loop too")

fruits=('banana','apple','orange','kiwi')
i=0;
while(i<len(fruits)):
    print(i,fruits[i])
    i+=1

print("===================places------------------")

places='bara','bardiya','kathmandu','jhapa','banke'
j=0
while(j<len(places)):
    print(places[j])
    j+=1




## joining two tuples


name='kushal','nikesh','unish'
age=20,19,20
print(name+age)

print(name*2)
print(age*2)


# methods of tuples
  

# count() and index()

print(name.count('nikesh'))# counts the occurance of item
print(name.index('unish'))# checks the index of given item