
# # // unpacking is method to bring back tuples to variables or give variable to each 

# # fruits = ("apple", "banana", "cherry")
# # (green,yellow,red)=fruits


# # print(green)
# # print(yellow)
# # print(red)

# fruits = ("apple", "banana", "cherry", "strawberry", "raspberry")
# (green,*tropic,red,pink)=fruits


print(green)
print(tropic)
print(red)
print(pink)

# so basically what * does is it packs until the last index/variable is given 


things=('fan','AC','washing machine','fridge','basin','oven')
(blades,cool,*misclanneous,heat)=things
print(blades)
print(cool)
print(misclanneous)
print(heat)