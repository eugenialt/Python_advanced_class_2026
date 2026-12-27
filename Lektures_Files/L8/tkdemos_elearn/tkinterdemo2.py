import tkinter as tk

#### event handling (clicking a button)

def clicked():
    print("CLICK !!!!")

if __name__ == "__main__":
    
    print("Hi, this is our first GUI application!")

    #create a window
    window = tk.Tk()

    #when executing this program, nothing will happen (at least you won't see anything), unless you start the mainloop (see below).

    window.title("SimpleGUI")
    lbl = tk.Button(window, text="Hello",command=clicked)
    lbl.grid(column=0,row=0)



    #uncomment to see the window
    tk.mainloop()

