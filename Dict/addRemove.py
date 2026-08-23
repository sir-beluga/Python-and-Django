car={
    'name':'BMW',
    'origin':'germany',
    'year':2019
}
print(car)
# adding items
car['color']='white'
print(car)
car.update({'design':'fireball'})
print(car)


car.update({"name":"audi"})
print(car)

# using pop 
car.pop("origin")
print(car)

car.popitem()
print(car)

# using del 
del car['origin']
print(car)
del car['name']
print(car)

car.clear()
print(car)