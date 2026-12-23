import tkinter as tk
from tkinter import messagebox

def math3d():
 import help.math
       
def resl_shekl():
    import help.resmshkel_help
    
def number():
    from help import numberrandomhelp
def passwordsaz():
    from help import passwordhelp
def mazreb1():
    from help import mazreb
def builde():
    from help import betonhelp    
windowmain=tk.Tk()
btnmath=tk.Button(windowmain, text='حجم و اندام شکل', command=math3d)
btnmath.grid(row=1, column=2, pady=5, padx=5)
btnmath.config(bg='RoyalBlue4')

btnresm=tk.Button(windowmain, text=' رسم شکل', command=resl_shekl)
btnresm.grid(row=1, column=1, pady=5, padx=5)
btnresm.config(bg='IndianRed3')

btnnum=tk.Button(windowmain, text=' تولید عدد تصادفی', command=number)
btnnum.grid(row=2, column=2, pady=5, padx=5)
btnnum.config(bg='DarkOrange3')

# btnpass=tk.Button(windowmain, text=' پسورد ساز', command=passwordsaz)
# btnpass.grid(row=2, column=1, pady=5, padx=5)
# btnpass.config(bg='cyan3')

btnmazreb=tk.Button(windowmain, text=' بدست اوردن مضرب', command=mazreb1)
btnmazreb.grid(row=3, column=2, pady=10, padx=10)
btnmazreb.config(bg='cornsilk3')

btnbuild=tk.Button(windowmain, text='بدست اوردن مصالح ساختمان', command=builde)
btnbuild.grid(row=3, column=1, pady=10, padx=10)
btnbuild.config(bg='antique white')
windowmain.mainloop()
