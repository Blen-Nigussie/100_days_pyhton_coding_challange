numbers = [1,1,2,3,5,8,13,21,34,55]

#TODO: Your are going to write a list comprehension to create a new list called result.
#TODO : the result should only contain even numbers

result = [num for num in numbers if num % 2 == 0]

print(result)
