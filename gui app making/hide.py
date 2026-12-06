import tkinter as tk

root =tk.Tk()

root.geometry("300x200")

def hide_button():

    button1.pack_forget()
    button2.pack_forget()

button1 = tk.Button(root, text="Button 1")

button1.pack()

button2 = tk.Button(root, text="Hide Button 1", command=hide_button)

button2.pack()

root.mainloop()