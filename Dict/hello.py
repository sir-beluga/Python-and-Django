# first example on  dictionary

myDict={
    "name":"Kushal",
    "age":20,
    "college":"Softwarica",
    "Passion":"gaming"
    }

# dict do not allows values with the same key 

print(myDict)
print(myDict["age"])

print(len(myDict))

car={
    "brand":"lamborghini",
    "model":"Urus",
    "year":2026,
    "electric":False,
    "color":["blue","yellow","green"]
}
print(car["color"])

# dict() constructor can be also used to make array

human=dict(name="kushal",country="Nepal",Age=20)
print(human)
