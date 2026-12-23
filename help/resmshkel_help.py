import tkinter as tk
from tkinter import messagebox

def main_web():
    import help.resmshekl
    
windowresmshkelhelp=tk.Tk()
btnRectangale=tk.Button(windowresmshkelhelp, text='اجرا ', command=main_web)
btnRectangale.grid(row=1, column=0, pady=5, padx=5)

tk.Label(windowresmshkelhelp, text=" این برنامه برای ساخت شکل های متنوع با رنگ مختلف  می باشد").grid(row=1, column=2, padx=10, pady=10)

windowresmshkelhelp.mainloop()