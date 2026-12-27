import tkinter as tk

if __name__ == "__main__":
    
    print("Hi, this is our first GUI application!")

    #create a window
    window = tk.Tk()

    lbl = tk.Label(window, text="Hello")
    lbl.grid(column=0,row=0)

    #when executing this program, nothing will happen (at least you won't see anything), unless you start the mainloop (see below).

    #uncomment to see the window
    tk.mainloop()
    print("END")






