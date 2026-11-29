from tkinter import *

window=Tk()
window.title('Events 😊')
window.geometry('100x100')

def handle_keypress(event):
    print(event.char)

window.bind("<Key>",handle_keypress)
def handle_click(event):
    print("the button was clicked!")
Btn=Button(text="red",bg="white")
Btn.pack()
Btn.bind("<Button-1>",handle_click)
window.mainloop()

