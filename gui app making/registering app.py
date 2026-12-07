
from tkinter import *
from tkinter import messagebox, filedialog, colorchooser
from tkinter import font as tkfont
import re
import os

root = Tk()
root.geometry("1000x650")
root.title("GOOFED FILE EDITOR")
root.configure(bg="white")

current_file = None
editor = None
status = None
current_font_size = 12
current_font_family = "Arial"

# ---------------- REGISTRATION SCREEN ----------------

heading = Label(
    root,
    text="Register For File Editing Now.",
    font=("Arial", 16),
    bg="light blue",
    fg="black"
)
heading.place(relx=0.5, y=40, anchor="n")

lbl1 = Label(root, text="Enter Your Name", bg="light blue", fg="red")
lbl2 = Label(root, text="Enter Your Email", bg="light blue", fg="red")

lbl1.place(x=330, y=150)
lbl2.place(x=330, y=200)

entry1 = Entry(root)
entry2 = Entry(root)

entry1.place(x=470, y=150)
entry2.place(x=470, y=200)


# ---------------- FILE FUNCTIONS ----------------

def new_file():
    global current_file

    if editor.edit_modified():
        answer = messagebox.askyesnocancel(
            "Unsaved Changes",
            "Do you want to save your changes?"
        )

        if answer is None:
            return
        elif answer:
            save_file()
            if editor.edit_modified():
                return

    editor.delete("1.0", END)
    current_file = None
    editor.edit_modified(False)
    root.title("Untitled - GOOFED FILE EDITOR")
    status.config(text="New file created")


def open_file():
    global current_file

    filepath = filedialog.askopenfilename(
        title="Open File",
        filetypes=[
            ("Text Files", "*.txt"),
            ("Python Files", "*.py"),
            ("All Files", "*.*")
        ]
    )

    if filepath:
        try:
            with open(filepath, "r", encoding="utf-8") as file:
                content = file.read()

            editor.delete("1.0", END)
            editor.insert("1.0", content)

            current_file = filepath
            editor.edit_modified(False)

            root.title(os.path.basename(filepath) + " - GOOFED FILE EDITOR")
            status.config(text="File opened successfully")

        except Exception as error:
            messagebox.showerror("Error", str(error))


def save_file():
    global current_file

    if current_file is None:
        save_as()
        return

    try:
        content = editor.get("1.0", "end-1c")

        with open(current_file, "w", encoding="utf-8") as file:
            file.write(content)

        editor.edit_modified(False)
        status.config(text="File saved successfully")

        messagebox.showinfo("Saved", "Your file has been saved!")

    except Exception as error:
        messagebox.showerror("Error", str(error))


def save_as():
    global current_file

    filepath = filedialog.asksaveasfilename(
        title="Save File As",
        defaultextension=".txt",
        filetypes=[
            ("Text Files", "*.txt"),
            ("Python Files", "*.py"),
            ("All Files", "*.*")
        ]
    )

    if filepath:
        try:
            content = editor.get("1.0", "end-1c")

            with open(filepath, "w", encoding="utf-8") as file:
                file.write(content)

            current_file = filepath
            editor.edit_modified(False)

            root.title(os.path.basename(filepath) + " - GOOFED FILE EDITOR")
            status.config(text="File saved successfully")

            messagebox.showinfo("Saved", "Your file has been saved!")

        except Exception as error:
            messagebox.showerror("Error", str(error))


def print_file():
    if current_file is None:
        messagebox.showwarning(
            "Print",
            "Please save your file before printing."
        )
        return

    try:
        if os.name == "nt":
            os.startfile(current_file, "print")
            status.config(text="Print request sent")
        else:
            messagebox.showinfo(
                "Print",
                "Open your saved file and print it using your computer's print option."
            )

    except Exception as error:
        messagebox.showerror("Print Error", str(error))


# ---------------- EDIT FUNCTIONS ----------------

def cut_text():
    editor.event_generate("<<Cut>>")


def copy_text():
    editor.event_generate("<<Copy>>")


def paste_text():
    editor.event_generate("<<Paste>>")


def select_all():
    editor.tag_add("sel", "1.0", "end-1c")
    editor.mark_set("insert", "1.0")
    editor.see("insert")
    return "break"


def undo():
    try:
        editor.edit_undo()
    except TclError:
        pass


def redo():
    try:
        editor.edit_redo()
    except TclError:
        pass


# ---------------- FORMAT FUNCTIONS ----------------

def apply_format(tag):
    try:
        editor.index("sel.first")
        editor.index("sel.last")

        if tag in editor.tag_names("sel.first"):
            editor.tag_remove(tag, "sel.first", "sel.last")
        else:
            editor.tag_add(tag, "sel.first", "sel.last")

    except TclError:
        messagebox.showwarning(
            "Format",
            "Please select some text first!"
        )


def choose_text_color():
    selected_color = colorchooser.askcolor(title="Choose Text Colour")

    if selected_color[1]:
        try:
            editor.index("sel.first")
            editor.index("sel.last")

            tag_name = "color_" + selected_color[1].replace("#", "")
            editor.tag_configure(tag_name, foreground=selected_color[1])
            editor.tag_add(tag_name, "sel.first", "sel.last")

        except TclError:
            messagebox.showwarning(
                "Text Colour",
                "Please select some text first!"
            )


def change_font(family):
    global current_font_family

    current_font_family = family
    editor.configure(
        font=(current_font_family, current_font_size)
    )


def change_font_size(size):
    global current_font_size

    current_font_size = size
    editor.configure(
        font=(current_font_family, current_font_size)
    )


# ---------------- VIEW FUNCTIONS ----------------

def zoom_in():
    change_font_size(min(current_font_size + 2, 48))


def zoom_out():
    change_font_size(max(current_font_size - 2, 6))


def reset_zoom():
    change_font_size(12)


# ---------------- HELP FUNCTIONS ----------------

def show_help():
    messagebox.showinfo(
        "GOOFED FILE EDITOR Help",
        "FILE:\nNew, Open, Save, Save As, Print and Exit.\n\n"
        "EDIT:\nUndo, Redo, Cut, Copy, Paste and Select All.\n\n"
        "FORMAT:\nBold, Italic, Underline, Font, Font Size and Text Colour.\n\n"
        "VIEW:\nZoom In, Zoom Out and Reset Zoom."
    )


def about():
    messagebox.showinfo(
        "About",
        "GOOFED FILE EDITOR\n\n"
        "Version 1.0\n\n"
        "A simple desktop file editing application."
    )


# ---------------- MENU BAR ----------------

def create_menu():
    menu_bar = Menu(root)

    # FILE MENU

    file_menu = Menu(menu_bar, tearoff=0)

    file_menu.add_command(label="New", command=new_file)
    file_menu.add_command(label="Open", command=open_file)
    file_menu.add_separator()
    file_menu.add_command(label="Save", command=save_file)
    file_menu.add_command(label="Save As", command=save_as)
    file_menu.add_separator()
    file_menu.add_command(label="Print", command=print_file)
    file_menu.add_separator()
    file_menu.add_command(label="Exit", command=root.destroy)

    menu_bar.add_cascade(label="File", menu=file_menu)

    # EDIT MENU

    edit_menu = Menu(menu_bar, tearoff=0)

    edit_menu.add_command(label="Undo", command=undo)
    edit_menu.add_command(label="Redo", command=redo)
    edit_menu.add_separator()
    edit_menu.add_command(label="Cut", command=cut_text)
    edit_menu.add_command(label="Copy", command=copy_text)
    edit_menu.add_command(label="Paste", command=paste_text)
    edit_menu.add_separator()
    edit_menu.add_command(label="Select All", command=select_all)

    menu_bar.add_cascade(label="Edit", menu=edit_menu)

    # FORMAT MENU

    format_menu = Menu(menu_bar, tearoff=0)

    format_menu.add_command(
        label="Bold",
        command=lambda: apply_format("bold")
    )

    format_menu.add_command(
        label="Italic",
        command=lambda: apply_format("italic")
    )

    format_menu.add_command(
        label="Underline",
        command=lambda: apply_format("underline")
    )

    format_menu.add_separator()

    font_menu = Menu(format_menu, tearoff=0)

    for family in ["Arial", "Calibri", "Consolas", "Courier New", "Times New Roman", "Verdana"]:
        font_menu.add_command(
            label=family,
            command=lambda f=family: change_font(f)
        )

    format_menu.add_cascade(label="Font", menu=font_menu)

    size_menu = Menu(format_menu, tearoff=0)

    for size in [8, 10, 12, 14, 16, 18, 20, 24, 28, 36, 48]:
        size_menu.add_command(
            label=str(size),
            command=lambda s=size: change_font_size(s)
        )

    format_menu.add_cascade(label="Font Size", menu=size_menu)

    format_menu.add_command(
        label="Text Colour",
        command=choose_text_color
    )

    menu_bar.add_cascade(label="Format", menu=format_menu)

    # VIEW MENU

    view_menu = Menu(menu_bar, tearoff=0)

    view_menu.add_command(label="Zoom In", command=zoom_in)
    view_menu.add_command(label="Zoom Out", command=zoom_out)
    view_menu.add_command(label="Reset Zoom", command=reset_zoom)

    menu_bar.add_cascade(label="View", menu=view_menu)

    # HELP MENU

    help_menu = Menu(menu_bar, tearoff=0)

    help_menu.add_command(label="Help", command=show_help)
    help_menu.add_command(label="About", command=about)

    menu_bar.add_cascade(label="Help", menu=help_menu)

    root.config(menu=menu_bar)


# ---------------- MAIN EDITOR SCREEN ----------------

def main_screen(name):

    heading.place_forget()
    lbl1.place_forget()
    lbl2.place_forget()
    entry1.place_forget()
    entry2.place_forget()
    register_btn.place_forget()

    root.geometry("1000x650")
    root.configure(bg="white")

    create_menu()

    # SIDEBAR

    sidebar = Frame(root, bg="#252525", width=180)
    sidebar.pack(side=LEFT, fill=Y)
    sidebar.pack_propagate(False)

    Label(
        sidebar,
        text="GOOFED FILE EDITOR",
        font=("Arial", 12, "bold"),
        bg="#252525",
        fg="white"
    ).pack(pady=25)

    Button(
        sidebar,
        text="New File",
        command=new_file,
        bg="#383838",
        fg="white",
        width=19
    ).pack(pady=8)

    Button(
        sidebar,
        text="Open File",
        command=open_file,
        bg="#383838",
        fg="white",
        width=19
    ).pack(pady=8)

    Button(
        sidebar,
        text="Save",
        command=save_file,
        bg="#383838",
        fg="white",
        width=19
    ).pack(pady=8)

    Button(
        sidebar,
        text="Save As",
        command=save_as,
        bg="#383838",
        fg="white",
        width=19
    ).pack(pady=8)

    Button(
        sidebar,
        text="Exit",
        command=root.destroy,
        bg="#9c3030",
        fg="white",
        width=19
    ).pack(side=BOTTOM, pady=20)

    # EDITOR AREA

    main_area = Frame(root, bg="white")
    main_area.pack(side=RIGHT, fill=BOTH, expand=True)

    Label(
        main_area,
        text=f"Welcome, {name}!",
        font=("Arial", 18, "bold"),
        bg="white",
        fg="#252525"
    ).pack(anchor="w", padx=20, pady=15)

    global editor, status

    editor = Text(
        main_area,
        font=("Arial", 12),
        wrap=WORD,
        undo=True,
        bg="#f5f5f5",
        fg="black",
        padx=15,
        pady=15
    )

    editor.pack(fill=BOTH, expand=True, padx=15, pady=10)

    # Formatting tags

    editor.tag_configure("bold", font=("Arial", 12, "bold"))
    editor.tag_configure("italic", font=("Arial", 12, "italic"))
    editor.tag_configure("underline", underline=True)

    editor.edit_modified(False)

    # STATUS BAR

    status = Label(
        main_area,
        text="Ready",
        bg="#dddddd",
        fg="black",
        anchor="w"
    )

    status.pack(fill=X, side=BOTTOM)


# ---------------- REGISTER FUNCTION ----------------

def register():

    name = entry1.get().strip()
    email = entry2.get().strip()

    if name == "":
        messagebox.showwarning(
            "Warning",
            "Please enter your name!"
        )

    elif email == "":
        messagebox.showwarning(
            "Warning",
            "Please enter your email!"
        )

    elif not re.fullmatch(
        r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
        email
    ):
        messagebox.showwarning(
            "Invalid Email",
            "Please enter a valid email address!"
        )

    else:
        messagebox.showinfo(
            "Success",
            f"Welcome, {name}! Registration successful."
        )

        main_screen(name)


register_btn = Button(
    root,
    text="Register",
    bg="dark blue",
    fg="white",
    command=register
)

register_btn.place(x=470, y=250)

root.mainloop()
