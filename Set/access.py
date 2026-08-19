name={'set','dictionary','tuple','lists'}
for i,item in enumerate(name):
    print(f"{i}  {item}")




colors={'blue','purple','green','red','black'}
for i,color in enumerate(colors):
    if color=="green":
        print(f"color green is found at index {i}")
    else:
        print("color not found")


names={'kushal','nikesh','unish'}
for i,name in enumerate(names):
    print(i,name)



places={'butwal','hetauda','bardiya','kaski'}
for i,place in enumerate(places):
    if place=="butwal":
        print("butwal is present")
    print(i,place)



institutes={'GGSC','CBES','JMSS','Mirror','SCOITEC'}
for i,institute in enumerate(institutes):
    print(i,institute)



## checking whether item in in the set.

newset={'apple','cider','vodka','rum','whiskey'}
print("apple" in newset)