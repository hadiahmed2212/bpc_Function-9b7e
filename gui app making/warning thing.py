from tkinter import *
from tkinter import messagebox

root=Tk()
root.title('WARNING')
root.geometry("200x200")

def msg():
    messagebox.showwarning('ALERT!⚠️', 'VIRUS FOUND, STOP IMMEDIATELLY')
btn=Button(text="Scan For Virus",command=msg)
btn.place(x=40,y=80)
root.mainloop()