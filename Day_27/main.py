import tkinter
window = tkinter.Tk()

window.title("My First GUI Program")
window.minsize(width = 500, height = 300)

#Lable
my_label = tkinter.Label(text ="I am a label", font=("Arial", 20))
my_label.pack()
my_label["text"] = "new text"
my_label.config(text = "New text")

#Button
def button_clicked():
    new_text = input.get()
    my_label.config(text = new_text)
# In the command we use the name of the function not the function
button = tkinter.Button(text = "Click Me" , command = button_clicked)
button.pack()

#Entry
input = tkinter.Entry(width = 10)
input.pack()
input.get()
#Text
text = tkinter.Text(height = 5, width = 30)
#Puts cursor in textbox
text.focus()
#Add some text to begin with
text.insert("end", "Ecample of multi-line text entry")
#Get's current value in textbox at line1, character 0
print(text.get("1.0", "end"))
text.pack()

#Spinbox
def spinbox_used():
    #gets the current value in spinbox
    print(spinbox.get())

spinbox = tkinter.Spinbox(from_ = 0, to = 10, width = 5, command = spinbox_used)
spinbox.pack()

#Scale
#Called with current scale value.
def scale_used(value):
    print(value)
scale = tkinter.Scale(from_ = 0, to = 100, width = 20, command = scale_used)
scale.pack()

#Checkbutton
def checkbutton_used():
    print(checked_state.get())

checked_state = tkinter.IntVar()
checkbutton = tkinter.Checkbutton(text = "Is On?", variable = checked_state,command = checkbutton_used)
checked_state.get()
checkbutton.pack()

#radio button
def radio_used():
    print(radio_state.get())

radio_state = tkinter.IntVar()
radiobutton1 = tkinter.Radiobutton(text = "option1",value= 1, variable = radio_state, command = radio_used)
radiobutton2 = tkinter.Radiobutton(text = "option2",value= 2, variable = radio_state, command = radio_used)
radiobutton1.pack()
radiobutton2.pack()

#List box
def listbox_used(event):
    print(listbox.get(listbox.curselection()))

listbox = tkinter.Listbox(height = 5, width = 30)
fruits = ["apple", "banana", "cherry"]
for item in fruits:
    listbox.insert(fruits.index(item), item)

listbox.bind("<<ListboxSelect>>", listbox_used)
listbox.pack()

window.mainloop()