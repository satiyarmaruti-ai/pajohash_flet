import tkinter as tk
from tkinter import messagebox

def main_web():
    import help.mathshap
    
winsowmath=tk.Tk()
btnRectangale=tk.Button(winsowmath, text='اجرا ', command=main_web)
btnRectangale.grid(row=1, column=0, pady=5, padx=5)

tk.Label(winsowmath, text=" این برنامه برای بدست اوردن محیط و مساحت شکل های دایره , مربع و مستطیل میباشد").grid(row=1, column=2, padx=10, pady=10)

winsowmath.mainloop()