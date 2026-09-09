import json
"""Convert from JSON to Python:
If you have a JSON string, you can parse it by using the json.loads() method.
"""
#some json
x='{"Name":"Kushal","Age":20,"college":"softwarica"}'
#parsing x 
y=json.loads(x)
# python dict
print(y["Age"])


Result='{"Name":"Kushal","Subject":"OOP","Marks":45.21}'

Value=json.loads(Result)
print(Value["Marks"])

"""Convert from Python to JSON
If you have a Python object, you can convert it into a
 JSON string by using the json.dumps() method."""

class10={"name":"Beluga","Roll no":12,"Position":"4th"}

make=json.dumps(class10)
print(make)


print(json.dumps(["apple",'banana']))


family={
    'name':'Heisenberg',
    'Age':50,
    'married':False,
    'divorced':True,
    'children':['jessie pinkman','walter jr'],
    'pets':None,
    "cars":[
        {"model":"BMW 230","color":"black"},
        {"model":"Mercedes Benz","color":"white"}
    ]
}
"""Use the indent parameter to define the numbers of indents:"""
n2=json.dumps(family,indent=4,separators=(",","="))
print(n2)

"""Use the separators parameter to change the default separator:"""