from tkinter import *
root= Tk()
root.geometry("500x500")
root.title("main window.")
def topwin():
    top= Toplevel()
    top.geometry("200x300")
    top.title("2nd window.")

    lbl1=Label(top,text="this is a toplevel window")
    lbl1.pack()
    top.mainloop()
lbl2=Label(root,text="this is a main window.")
btn1=Button(root,text="click here.",command=topwin)
lbl2.pack()
btn1.pack()
root.mainloop()