myset={'name','age','class'}
print(myset)

# we cannot change the items of set but we can add or remove items into it 
# A set is a collection which is unordered, unchangeable*, and unindexed.


fruits={'apple','banana','orange','apple'}
print("The duplicates of set are printed only one time",fruits)

# unindexed means the items cannot be accessed with the help of indexes
# unordered means the items are not ordered and each time we print them we get totally different items


# True and 1 are considered as duplicate items, 


example={'name','age',True,1,False,0}
print(example)


# we can create empty set using set() or can create normal set too 


hello=set(('kushal','somesh',True))
empty=set()
print(hello,empty)