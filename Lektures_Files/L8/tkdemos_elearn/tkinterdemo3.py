from tkinter import *
 
root = Tk()
root.geometry("200x150")
root.config(bg="yellow")

frame = Frame(root)
frame.pack()
 
leftframe = Frame(root)
leftframe.config(bg="blue")
leftframe.pack(side=LEFT)
 
rightframe = Frame(root)

rightframe.pack(side=RIGHT)
rightframe.config(bg="red")
 
label = Label(frame, text = "Hello world")
label.pack()
 
button1 = Button(leftframe, text = "Button1")
button1.pack(padx = 3, pady = 3)
button2 = Button(rightframe, text = "Button2",height=3)
button2.pack(padx = 3, pady = 3)
button3 = Button(leftframe, text = "Button3")
button3.pack(padx = 3, pady = 3)
 
root.title("Test")
root.mainloop()