import csv

# with open("weather_data.csv") as csv_file:
#     data = csv_file.readlines()
#     print(data)

# with open("weather_data.csv") as data_file:
#     data = csv.reader(data_file)
#     #print(data) # csv reader object
#     temperatures = []
#     for row in data:
#         if row[1] != "temp":
#             temperatures.append(int(row[1]))
#
#     print(temperatures)

import pandas
data = pandas.read_csv("weather_data.csv")
# print(type(data))
# print(data)
# print(data["temp"])
# print(type(data["temp"]))

# data_dic = data.to_dict()
# print(data_dic)

# temp_list = data["temp"].tolist()
# print(temp_list)

# avg_temp = sum(temp_list) / len(temp_list)
# print(avg_temp)
#
# print(data["temp"].mean())
# print(data["temp"].max())

# Get data in columns
# data.condition   we use as attribute

# Get Data in Rows
# print(data[data["day"] =="Monday"])

# print(data[data["temp"]== data["temp"].max()])
#
# monday = data[data.day == "Monday"]
# print(monday.condition)
# monday_temp = monday.temp
# monday_temp_f = monday_temp * 1.8 + 32
# print(monday_temp_f)

#Create a data frame from scratch
data_dict = {
    "students" : ["Amy","James", "aje"],
    "scores " : [76,56,65]
}

student_data = pandas.DataFrame(data_dict)
student_data.to_csv("new_data.csv")
print(student_data)