#TODO you are going to create a list called result
#TODO the result contain the numbers that are common in both files

with open("file1.txt") as file_one:
    list_one = file_one.read().splitlines()
    #print(file_one)

with open("file2.txt") as file_two:
    list_two = file_two.read().splitlines()

# combined_list = list_one + list_two
# print(combined_list)

result = [int(num) for num in list_one if num in list_two]
print(result)



