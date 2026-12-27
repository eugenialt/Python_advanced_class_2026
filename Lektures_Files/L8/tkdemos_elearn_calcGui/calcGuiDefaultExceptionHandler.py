import tkinter as tk
import tkinter.simpledialog
#from calc import Calc   ##TODO use your calc here

#import traceback   ##defaultExceptionHandler (optional)


def defaultExceptionHandler(exc_type, exc_value, exc_traceback): ##defaultExceptionHandler
        #message = ''.join(traceback.format_exception(exc_type,
        #                                             exc_value,
        #                                             exc_traceback))
        #tk.messagebox.showerror('Error', message)
        tk.messagebox.showerror('Error', exc_value)



window = tk.Tk()
window.title("RPN Calc")
window.geometry('300x30')

window.report_callback_exception = defaultExceptionHandler  ##defaultExceptionHandler

lbl = tk.Label(window, text="RPN input:")
lbl.grid(column=0,row=0)

txt = tk.Entry(window)
txt.grid(column=1,row=0)

labelName = tk.Label(window)
labelName.grid(column=3, row=0)



def cmdButton(event = None): 
    input = txt.get()
    result = Calc.eval(input)                        ## TODO invoke your calc here   
    labelName.config(text=result)   
    #Note: we do not catch exceptions here....            ##defaultExceptionHandler 
    txt.focus()


txt.focus()

btn = tk.Button(window, text="=",command=cmdButton)
txt.bind('<Return>', cmdButton)
btn.grid(column=2, row=0)

window.eval('tk::PlaceWindow . center')   #center window on screen

tk.mainloop()
