user_profile = {
    "username": "coder123",
    "email": "coder123@example.com",
    "joined_year": 2024,
    "is_active": True
}

# for keys
for i in user_profile:
    print(i)

for i in user_profile.keys():
    print(i)
print("-----------------------------------------")
## for values
for i in user_profile:
    print(user_profile[i])
print('==========================================')
for x in user_profile.values():
    print(x)


print("-_____________-------------------________________")
print("-_____________-------------------________________")

# for key value pairs

for i,j in user_profile.items():
    print(i,"=",j)




# copying dictionary 

thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}


## copying dictionary 
myDict=thisdict.copy()
print(myDict)

newdict=dict(myDict)
print(newdict)