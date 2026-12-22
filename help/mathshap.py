#در این پروژ مساحت و محیط اشکال دایر .مربع و مستطیل یکجا بررسی میشود 
import tkinter as tk
from tkinter import messagebox

def rectangle():
    import help.shapRectangle
def cercel() :
    import help.Circl
def squareCommand() :
    import help.square

winsowmathshap=tk.Tk()
winsowmathshap.title('برنامه مساحت و محیط اشکال ریاضی ')

tk.Label(winsowmathshap, text='پیداکردن مساحت و محیط اشکال ریاضی').grid(row=0, column=1, padx=5, pady=5)

btnRectangale=tk.Button(winsowmathshap, text='مستطیل', command=rectangle)
btnRectangale.grid(row=1, column=0, pady=5, padx=5)

btnCircl=tk.Button(winsowmathshap, text='دایره', command=cercel)
btnCircl.grid(row=1, column=1, pady=5, padx=5)


btnsquare=tk.Button(winsowmathshap, text='مربع', command=squareCommand)
btnsquare.grid(row=1, column=2, pady=5, padx=5)

winsowmathshap.mainloop()