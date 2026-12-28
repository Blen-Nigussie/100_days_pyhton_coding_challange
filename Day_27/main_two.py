import tkinter
window = tkinter.Tk()

window.title("My First GUI Program")
window.minsize(width = 500, height = 300)
window.config(padx = 20, pady = 20)
def button_clicked():
    new_text = input.get()
    my_label.config(text = new_text)

window.title("My First GUI Program")
window.minsize(width = 500, height = 300)

#Lable
my_label = tkinter.Label(text ="I am a label", font=("Arial", 20))
my_label.config(text = "New text")
my_label.grid(column = 0, row = 0)
my_label.config(padx = 50, pady = 50)

#Button

new_button = tkinter.Button(text = "New Button", command = button_clicked)
new_button.grid(column = 2, row = 0)

# In the command we use the name of the function not the function
button = tkinter.Button(text = "Click Me" , command = button_clicked)
button.grid(column = 1, row = 1)

#Entry
input = tkinter.Entry(width = 10)
print(input.get())
input.grid(column = 3, row = 2)

window.mainloop()