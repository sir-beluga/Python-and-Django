# def sum_list(numbers):
#     if len(numbers)==0:
#         return 0
#     else:
#         return numbers[0]+sum_list(numbers[1:])


# l1=[1,2,3,4,5,6]
# print(sum_list(l1))


def list_sum(digits):
    if len(digits)==0:
        return 0
    else:
        return digits[0]+list_sum(digits[1:])

value=[0,10,20,30,40,50,60,70,80,90,100]
print(list_sum(value))


# max value in a list 

def find_max(numbers):
    if len(numbers)==1:
        return numbers[0]
    else:
        rest=find_max(numbers[1:])
        return numbers[0] if numbers[0] > rest else rest 

mL=[0,4,5,2,7]
print(find_max(mL))

mm=[1,2,3,4,5]
print(max(mm))