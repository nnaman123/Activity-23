#add 2 lists using map and lambda
list1 = [1, 2, 3, 4]
list2 = [5, 6, 7, 8]
result = map(lambda x, y: x + y, list1, list2)
print ("The sum of two lists is:", list(result))

#using map
nums = [1, 2, 3, 4, 5]
def sq(n):  
    return n * n
square = list(map(sq, nums))
print("The square of the list is:", square)