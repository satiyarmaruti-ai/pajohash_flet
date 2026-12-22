import tkinter as tk
from tkinter import messagebox

def main_web():
    import help.mazrab2number
    
def main_web1():
    import help.mazrab3number
    
windowmazrab=tk.Tk()
btnmaz2=tk.Button(windowmazrab, text='دو رقمی ', command=main_web)
btnmaz2.grid(row=1, column=0, pady=5, padx=5)

btnmaz3=tk.Button(windowmazrab, text='سه رقمی  ', command=main_web1)
btnmaz3.grid(row=1, column=1, pady=5, padx=5)

tk.Label(windowmazrab, text="  این برنامه برای بدست اوردن مضرب میباشد ").grid(row=1, column=2, padx=10, pady=10)

windowmazrab.mainloop()