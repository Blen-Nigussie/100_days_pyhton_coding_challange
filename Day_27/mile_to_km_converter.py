from tkinter import *
window = Tk()

window.title("Mile to Km Converter")
window.minsize(width = 400, height = 200)
window.config(padx = 40, pady = 40)

def mile_to_km():
    mile = input.get()
    km = (float(mile) * 1.60934)
    km = round(km, 2)
    label_three.config(text = f"{km}")


#Entry
input = Entry(width = 10)
print(input.get())
input.grid(column = 1, row = 0)


#Label
label_one = Label(text = "Miles")
label_one.grid(column = 2, row = 0)
label_one.config(padx = 20, pady = 20)

label_two = Label(text = "is equal to")
label_two.grid(column = 0, row = 1)
label_two.config(padx = 20, pady = 20)

label_three = Label(text = 0)
label_three.grid(column = 1, row = 1)
label_three.config(padx = 20, pady = 20)

label_four = Label(text = "Km")
label_four.grid(column = 2, row = 1)
label_four.config(padx = 20, pady = 20)

#Button
calculate_button = Button(text ="Calculate", command = mile_to_km)
calculate_button.grid(column = 1, row = 2)


window.mainloop()