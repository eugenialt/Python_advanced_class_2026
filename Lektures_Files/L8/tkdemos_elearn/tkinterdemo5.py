import tkinter as tk

import tksheet

top = tk.Tk()

sheet = tksheet.Sheet(top)



sheet.set_sheet_data([[f"{ri+cj}" for cj in range(5)] for ri in range(5)])

# table enable choices listed below:

sheet.enable_bindings(("single_select",
                       "row_select",
                       "column_width_resize",
                       "arrowkeys",
                       "right_click_popup_menu",
                       "rc_select",
                       "rc_insert_row",
                       "rc_delete_row",
                       "copy",
                       "cut",
                       "paste",
                       "delete",
                       "undo",
                       "edit_cell"))

print(sheet.get_column_data(1))
sheet.headers(f"Header {c}" for c in ["X","Y","Z"])
sheet.change_theme("light green")
sheet.highlight_cells(column = 0, bg = "#ed4337", fg = "white", canvas = "header")
sheet.highlight_cells(column = 1, row=3, bg = "black", fg = "white")


top.grid_columnconfigure(0, weight = 1)   #important for resizing the window
top.grid_rowconfigure(0, weight = 1)      #important for resizing the window
sheet.grid(column=0,row=0,columnspan = 4,sticky = "nswe")  #the parameters are important for resizing the window


from matplotlib.figure import Figure 
from matplotlib.backends.backend_tkagg import (FigureCanvasTkAgg,  
NavigationToolbar2Tk) 

fig = Figure(figsize = (5, 5), 
                 dpi = 100) 
  
# list of squares 
y = [i**2 for i in range(101)] 

# adding the subplot 
plot1 = fig.add_subplot(111) 

# plotting the graph 
plot1.plot(y) 

# creating the Tkinter canvas 
# containing the Matplotlib figure 
canvas = FigureCanvasTkAgg(fig, master = top)   
canvas.draw() 

canvas._tkcanvas.grid()


top.mainloop()
