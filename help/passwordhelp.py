import tkinter as tk
from tkinter import messagebox

def main_web():
    import help.password
    
    
windowpasswordhelp=tk.Tk()
btnRectangale=tk.Button(windowpasswordhelp, text='اجرا ', command=main_web)
btnRectangale.grid(row=1, column=0, pady=5, padx=5)

tk.Label(windowpasswordhelp, text=" این برنامه برای تولید پسورد با عدد میباشد با طول دلخواه ").grid(row=1, column=2, padx=10, pady=10)

windowpasswordhelp.mainloop()
pass