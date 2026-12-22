#In this case we don't need to add the close() method manually

#----- This is to read the file ---
# with open("my_file.txt") as file:
#     contents = file.read()
#     print(contents)


#------ what if i want to write on it
# If we want to replace the old text inside that file we use 'w'
# If we want to add only and not removing previous we use 'a' as a mode
# with open("my_file.txt", mode= "a") as file:
#     file.write("\nNew test is just added")


#---- If the file doesn't exist and the mode is write mode it creates a new file

with open("new_file.txt", mode= "w") as file:
    file.write("New test is just added")


#--- we can work using relative and absolute path
#  where relative path u are
#  