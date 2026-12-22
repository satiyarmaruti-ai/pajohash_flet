import tkinter as tk
from tkinter import messagebox

def main_web():
    import help.numberrandom
    
numberrandomhelp=tk.Tk()
btnRectangale=tk.Button(numberrandomhelp, text='اجرا ', command=main_web)
btnRectangale.grid(row=1, column=0, pady=5, padx=5)

tk.Label(numberrandomhelp, text=" این برنامه برای تولید تصادفی عدد میباشد ").grid(row=1, column=2, padx=10, pady=10)

numberrandomhelp.mainloop()