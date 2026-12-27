import tkinter as tk
import tkinter.simpledialog
#from tkinter import *


print("Hi")
window = tk.Tk()
window.title("Welcome")
window.geometry('350x200')

lbl = tk.Label(window, text="Your first name!")
lbl.grid(column=0,row=0)

txt = tk.Text(window,height=1, width=20)    #Alternative: use tk.Entry (note: also adapt cmdButton!)
txt.grid(column=1,row=0)

labelName = tk.Label(window)
labelName.grid(column=0, row=2)

def cmdButton(event = None): 
    print("clicked!!!!!!")
    s= tk.simpledialog.askstring("Dialog", "Your last Name:",parent=window)
    if s is not None:
        labelName.config(text="Hello, {} {}!".format(txt.get(1.0,tk.END+"-1c"),s))   #to eliminate the \n character, we read until the end minus one character. ---- Use tk.Entry instead (for single-line inputs) -> txt.get()
    txt.focus()

txt.focus()

btn = tk.Button(window, text="Click Me",command=cmdButton)
txt.bind('<Return>', cmdButton)
btn.grid(column=2, row=0)

def cmdExit():
    window.destroy()

def cmdAbout():
    tk.messagebox.showinfo("About", "version 0.1")


menu = tk.Menu(window)
about = tk.Menu(menu)
about.add_command(label="About",command=cmdAbout)
about.add_separator()
about.add_command(label="Exit",command =cmdExit)
menu.add_cascade(label = "File", menu=about)

window.config(menu=menu)


tk.mainloop()
