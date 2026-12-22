import tkinter as tk
from tkinter import messagebox

def main_web():
    import beton
    
winsowhelpbeton=tk.Tk()
btnRectangale=tk.Button(winsowhelpbeton, text='اجرا ', command=main_web)
btnRectangale.grid(row=1, column=0, pady=5, padx=5)

tk.Label(winsowhelpbeton, text="این برنامه برای بدست اوردن تقریبی مصالح ساختمانی میباشد").grid(row=1, column=2, padx=10, pady=10)

winsowhelpbeton.mainloop()