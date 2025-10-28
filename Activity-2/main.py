#zip elements of 2 lists
list1 = ['a', 'b', 'c', 'd']
list2 = [1, 2, 3, 4]
s3 = list(zip(list1, list2))
print(s3, "\n")

#zip elements of 2 lists
#print elements 1 by 1 but elements of 2nd list in reverse order
list1 = ['w', 'x', 'y', 'z']
list2 = [1, 2, 3, 4]
for x, y in zip(list1, list2[::-1]):
    print(x, y)

#zip into dictionary
stocks = ['GOOG', 'AAPL', 'MSFT', 'AMZN']
prices = [520.54, 91.34, 45.23, 306.21]

new_dict = dict(zip(stocks, prices))
print("\n", new_dict)