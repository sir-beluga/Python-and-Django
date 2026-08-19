# union and update

set1={1,2,3,4}
set2={'a','b','c','d'}

result=set1.union(set2)
print(result)


# union returns new set while update updates the existing set 

set1.update(set2)
print(set1)


# intersection gives new value while intersection_update updates existing value
fruits={'apple','carrot','tomatoes','orange'}
veggies={'carrot','tomatoes','cauli','cabbage'}

dsa=fruits.intersection(veggies)
print(dsa)

fruits.intersection_update(veggies)
print(fruits)

# difference removes the duplicates

fruits={'apple','carrot','tomatoes','orange'}
veggies={'carrot','tomatoes','cauli','cabbage'}

pop=fruits.difference(veggies)
print(pop)

fruits.difference_update(veggies)
print(fruits)

# symmetric difference removes the matching elements 

setA={1,2,3,4,5,6}
setB={1,3,4,'a','b','c'}
point=setA.symmetric_difference(setB)
print(point)

setA.symmetric_difference_update(setB)
print(setA)