import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from math import *

stop = 0
γ = 0.577215664901532860606512090082402431042
G = 0.915965594177219015054603514932384110774

def main():
    # Getting the Values
    scale = scale_value.get()
    canvas_width = canvas.winfo_width()
    canvas_height = canvas.winfo_height()
    color = combobox_color.get()

    # Infill Checker
    if infill.get():
        is_fill = color
    else:
        is_fill = "white"
    
    # Getting the Values and Input Treatment
    try:
        iterations = int(entry_iterations.get().strip())
    except:
        messagebox.showwarning("Iterations: Input Error", "Missing or Incorect Value")
        return
    
    try:
        point_size = int(entry_point.get())
    except:
        messagebox.showwarning("Points Size: Input Error", "Missing or Incorect Value")
        return
    
    try:
        delay = int(entry_delay.get())
    except:
        messagebox.showwarning("Delay: Input Error", "Missing or Incorect Value")
        return

    try:
        center_size = int(entry_center.get())
    except:
        messagebox.showwarning("Center Point Size: Input Error", "Missing or Incorect Value")
        return
    
    try: 
        ratio = eval(entry_ratio.get().strip())
    except:
        messagebox.showwarning("Ratio: Input Error", "Missing or Incorect Value")  
        return

    # Center Coordinates
    a = canvas_width/2
    b = canvas_height/2

    # Point Coordinates
    x1 = a 
    y1 = b + point_size + center_size

    # Coordinates Computer
    def cor(x, y):
        cor1 = x - point_size/2
        cor2 = y - point_size/2
        cor3 = x + point_size/2
        cor4 = y + point_size/2
        return cor1, cor2, cor3, cor4

    # Rotation
    fi = 2*pi*ratio
    def rotation(x0,y0,fi):
        x = a+(x0-a)*cos(fi)-(y0-b)*sin(fi)
        y = b+(x0-a)*sin(fi)+(y0-b)*cos(fi)
        return x, y

    # Main Draw Function
    def draw(c, x1, y1, d, a, b, iterations, scale, point_size, ratio, delay, color, is_fill):
        global stop
        if stop == 1:
            stop = 0
            return
        canvas.create_oval(cor(*rotation(x1,y1,fi)), outline=color, fill=is_fill)
        x1, y1= rotation(x1, y1, fi)
        d += 1
        if ratio*d >= 1:
            x1 += (x1-a)/(sqrt((x1-a)**2+(y1-b)**2))*(scale*point_size)
            y1 += (y1-b)/(sqrt((x1-a)**2+(y1-b)**2))*(scale*point_size)
            d = 0
        if c < iterations:
            root.after(delay, lambda: draw(c+1, x1, y1, d, a, b, iterations, scale, point_size, ratio, delay, color, is_fill))
        
    # Clear the Canvas
    canvas.delete("all")

    # Center Point
    canvas.create_oval(a - center_size/2, b - center_size/2, a + center_size/2, b + center_size/2, outline='black',fill='black')
    
    # Figure Generation
    draw(0, x1, y1, 0, a, b, iterations, scale, point_size, ratio, delay, color, is_fill)

def destroy():
    # Exits the Program
    answer = messagebox.askyesno("Confirmation", "Are you sure you want to close the program?")
    if answer:
        root.destroy()

def update_val(event):
    # Updates the Value for the "Scale" slider
    curvalue = scale_value.get()
    label_curvalue.configure(text=f"Scale: {curvalue:0.2f}")

def clear():
    # Clears the Canvas
    global stop
    stop = 1
    canvas.delete("all")

def insert_value(value):
    # Inserts the Value from "Button" to "Column"
    entry_ratio.delete(0, "end")
    entry_ratio.insert(0, value)

# Main Window
root = tk.Tk()
root.title("Ratio-Based Figure Generation")
root.attributes('-fullscreen', True)

# Style
style = ttk.Style()
style.theme_use("clam")

# "Draw" Area
canvas_frame = ttk.Frame(root, borderwidth=2, relief="groove")
canvas_frame.pack(pady=10)

# Canvas
canvas = tk.Canvas(canvas_frame, width=root.winfo_screenwidth()*0.75, height=root.winfo_screenheight()*0.7, bg="white")
canvas.pack(fill=tk.BOTH, expand=True)

# Frame
frame = ttk.Frame(root)
frame.pack(pady=10)

# Scale Slider Label
label_curvalue = ttk.Label(frame, text="Scale: 0")
label_curvalue.grid(row=0, column=0, padx=5, pady=5)

# Scale Slider
scale_value = ttk.Scale(frame, from_=0, to=2, length=200, orient="horizontal", command=update_val)
scale_value.grid(row=0, column=1, padx=5, pady=5)
scale_value.set(1)

# Iterations Label
label_iterations = ttk.Label(frame, text="Iterations:")
label_iterations.grid(row=1, column=0, padx=5, pady=5)

# Iterations Column
entry_iterations = ttk.Entry(frame)
entry_iterations.grid(row=1, column=1, padx=5, pady=5)
entry_iterations.insert(0, 1500)

# Ratio Label
label_ratio = ttk.Label(frame, text="Ratio:")
label_ratio.grid(row=3, column=0, padx=5, pady=5)

# Ratio Column
entry_ratio = ttk.Entry(frame)
entry_ratio.grid(row=3, column=1, padx=5, pady=5)
entry_ratio.insert(0, "11/23")

# Delay Label
label_delay = ttk.Label(frame, text="Delay:")
label_delay.grid(row=4, column=0, padx=5, pady=5)

# Delay Column
entry_delay = ttk.Entry(frame)
entry_delay.grid(row=4, column=1, padx=5, pady=5)
entry_delay.insert(0, "1")

# Point Size Label
label_point = ttk.Label(frame, text="Points Size:")
label_point.grid(row=5, column=0, padx=5, pady=5)

# Point Size Column
entry_point = ttk.Entry(frame)
entry_point.grid(row=5, column=1, padx=5, pady=5)
entry_point.insert(0, "7")

# Center Size Label
label_center = ttk.Label(frame, text="Center Point Size:")
label_center.grid(row=6, column=0, padx=5, pady=5)

# Center Size Column
entry_center = ttk.Entry(frame)
entry_center.grid(row=6, column=1, padx=5, pady=5)
entry_center.insert(0, "15")

# Color Label
label_color = ttk.Label(frame, text="Color:")
label_color.grid(row=7, column=0, padx=5, pady=5)

# Colors List and Combobox
colors = ["Black", "Red", "Blue", "Green", "Yellow", "Purple"]
combobox_color = ttk.Combobox(frame, values=colors, state="readonly")
combobox_color.grid(row=7, column=1, padx=5, pady=5)
combobox_color.current(0)

# Infill Checker
infill = tk.IntVar()
infill_checkbox = ttk.Checkbutton(root, text="Infill", variable=infill)
infill_checkbox.place(x = 20, y = 10)

# Insert Value Buttons
button_1 = ttk.Button(root, text="Golden Ratio", command=lambda: insert_value("(1+sqrt(5))/2"))
button_1.place(x = 20, y = 50)

button_2 = ttk.Button(root, text="π", command=lambda: insert_value("1/pi"))
button_2.place(x = 20, y = 90)

button_3 = ttk.Button(root, text="Square Root of 2", command=lambda: insert_value("1/sqrt(2)"))
button_3.place(x = 20, y = 130)

button_4 = ttk.Button(root, text="Euler's Number", command=lambda: insert_value("1/e"))
button_4.place(x = 20, y = 170)

button_5 = ttk.Button(root, text="Euler's Constant", command=lambda: insert_value("1/γ"))
button_5.place(x = 20, y = 210)

button_6 = ttk.Button(root, text="Catalan's constant", command=lambda: insert_value("1/G"))
button_6.place(x = 20, y = 250)

# Main Draw Button
button_main = ttk.Button(root, text="Draw", command=main)
button_main.place(x = 20, y = 320)

# Clear Button
button_clear = ttk.Button(root, text="Clear", command=clear)
button_clear.place(x = 20, y = 360)

# Exit Button
button_destroy = ttk.Button(root, text="Exit", command=destroy)
button_destroy.place(x = 20, y = 430)

# Launch the Program
root.mainloop()