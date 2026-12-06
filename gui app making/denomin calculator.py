from tkinter import *
from tkinter import messagebox
from PIL import Image,ImageTk
root= Tk()
root.title("calculate")
root.geometry("650x400")
upload=Image.open("app_")
upload=upload.resize((300,300))
image=ImageTk.PhotoImage(upload)
label = Label(root, image=image, bg="light blue")
label.place(x=180, y=20)
label1 = Label(root,text="Hey User! Welcome to Denomination Counter Application.",bg="light blue")
label1.place(relx=0.5, y=340, anchor=CENTER)
def msg():
    msbox=messagebox.showinfo("Alert!","Do you want to calculate?")
    if msbox=="ok":
        topwin()
button1 = Button(root,text="Let's get started!",command=msg,bg="brown",fg="white")
button1.place(x=260, y=360)
def topwin():
    top=Toplevel()
    top.title("calculate now.")
    top.configure(bg="light_grey",fg="red")
    label = Label(top, text="Enter total amount", bg="light grey")

    entry = Entry(topwin)

    lbl = Label(top,text="Here are number of notes for each denomination",bg="light grey")
    l1 = Label(top, text="2000", bg="light grey")
    l2 = Label(top, text="500", bg="light grey")
    l3 = Label(top, text="100", bg="light grey")
    t1=Entry(top)
    t2=Entry(top)
    t3=Entry(top)
root.mainloop()