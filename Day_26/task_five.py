weather_c = {
    "Monday":12,
    "Tuesday":14,
    "Wednesday":15,
    "Thursday":14,
    "Friday":21,
    "Saturday":22,
    "Sunday":24,
}
#TODO create a new dictionary that show dictionary in Farhanite

weather_f = {day:temp*1.8 + 32 for (day,temp) in weather_c.items()}

print(weather_f)