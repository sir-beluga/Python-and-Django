# copy disjoint sebset and superset here

set1={1,2,4,5,6}
set2=set1.copy()# makes a copy of set 
set2.add(3)
print(set2)

# disjoint gives true if no matching but false if 1 or more than 1 matching elements
setA={1,2,4,5,6}
result=set1.isdisjoint(setA)
print(result)

# subset : returns true is item is subset of given set 
setX={1,2,3,4,5,6}
setY={1,2,3,}
main=setY.issubset(setX)
print(main)

print(setX.issuperset(setY))