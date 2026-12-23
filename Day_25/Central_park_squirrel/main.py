import pandas

data = pandas.read_csv('Central_park_squirrel.csv')
gray_squirrel_count = len(data[data["Primary Fur Color"] == "Gray"])
black_squirrel_count = len(data[data["Primary Fur Color"] == "Black"])
cinnamon_squirrel_count = len(data[data["Primary Fur Color"] == "Cinnamon"])

data_dict = {
    "fur color" : ["Gray", "Black", "Cinnamon"],
    "Count" : [gray_squirrel_count, black_squirrel_count, cinnamon_squirrel_count]
}

df = pandas.DataFrame(data_dict)
df.to_csv("squirrel_count.csv")



