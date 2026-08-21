accessEg=dict(name="Kushal",age=19,college="Softwarica")

x=accessEg.get("college") # using .get() to access the value of certain key
print(x)

print(accessEg["name"])

y=accessEg.keys() # used to get keys of the given dictionary
print(y)


car={
    "brand":"ford",
    "model":"Mustang",
    "year":2001
    }

car["brand"]="Toyota"
car["design"]="Flame"

print(car["brand"])
print(car.keys())
car["Color"]="white"
print(car)

print(car.values())


# updating values
print(car)# before update 
car["year"]=2006
print(car) # after update

# getting key, value pair

print(car.items()) # using .items() method

if "model" in car:
    print("yeas model exists")
else:
    print(" NO ")