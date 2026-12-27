import tkinter as tk
import tkinter.simpledialog
#from calc import Calc   ##TODO use your calc here

window = tk.Tk()
window.title("RPN Calc")
window.geometry('300x30')

lbl = tk.Label(window, text="RPN input:")
lbl.grid(column=0,row=0)

txt = tk.Entry(window)
txt.grid(column=1,row=0)

labelName = tk.Label(window)
labelName.grid(column=3, row=0)

def cmdButton(event = None): 
    input = txt.get()
    try:
      result = Calc.eval(input)   ## TODO invoke your calc here   
      labelName.config(text=result)   
    except Exception as e:
      tk.messagebox.showerror(title="Error", message=e)
    txt.focus()

    
txt.focus()

btn = tk.Button(window, text="=",command=cmdButton)
txt.bind('<Return>', cmdButton)
btn.grid(column=2, row=0)

window.eval('tk::PlaceWindow . center')   #center window on screen

tk.mainloop()
