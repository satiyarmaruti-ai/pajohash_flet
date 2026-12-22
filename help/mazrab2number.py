import tkinter as tk


def chekmzerb():
    num1=int(E1.get().strip())
    num2=int(E2.get().strip())

    if (num1%num2)==0:
        label.configure(text=f"عدد {num1} مضرب عدد {num2} می باشد")
    elif (num2%num1)==0:
        label.configure(text=f"عدد {num2} مضرب عدد {num1} می باشد")
    else:
        label.configure(text=f"عدد {num2} مضرب عدد {num1} همدیگر نمی باشند")



windowmazrab2num=tk.Tk()
windowmazrab2num.title("بررسی مضرب دو عدد")
# windowmazrab2num.geometry("500*500")
E1=tk.Entry(windowmazrab2num)
E1.grid(row=0, column=0)
tk.Label(windowmazrab2num, text='عدد اول').grid(row=0, column=1,padx=5,pady=5)

E2=tk.Entry(windowmazrab2num)
E2.grid(row=1, column=0)
tk.Label(windowmazrab2num, text='عدد دوم').grid(row=1, column=1, padx=5,pady=5)

btnlogin1=tk.Button(windowmazrab2num, text="بررسی", command=chekmzerb)
btnlogin1.grid(row=2, column=0, pady=5, padx=5)

label=tk.Label(windowmazrab2num, text='')
label.grid(row=3, column=0, padx=5, pady=5)


windowmazrab2num.mainloop()