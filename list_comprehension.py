#doubles = [expression for value in iterable]

doubles = [x*2 for x in range(1,11)]
print(doubles)

numbers = [1,-2,3,-4,5,-6]
pos_num =[num for num in numbers if num >=0]
neg_num = [num for num in numbers if num <= 0]

print(pos_num)
print(neg_num)