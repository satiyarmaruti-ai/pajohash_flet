import random
import tkinter as tk
from tkinter import messagebox as msg

reshte = "0123456789"
def tolid_tasadofi():
  
    tedad = int(numEntrytedadadad.get())
    if tedad<=0:
      return""
    list1 = []
    for i in range(tedad ):
      list1.append(random.choice(reshte))

# چویز برای این است که یک عدد تصادفی را بین این 10 عدد انتخاب کند

    return list1
  
# این تابع برای به دست اوردن اعداد تصادفی است

def tolid_adad():
  list2 = tolid_tasadofi()


  adadlist = "".join(list2)

# جوین برای این است که اعداد را بهم بچسپاند

  adadtasadofi.config(text=adadlist)

    
  jam = 0
  for j in list2:
    jam += int(j)

    jamadad.config(text=str(jam))
  
    


def pakkardn():
  
  numEntrytedadadad.delete(0,tk.END)
  adadtasadofi.config(text="")
  jamadad.config(text="")

# این تابع برای پاک کردن ساخته شده است

windownumberrandom = tk.Tk()
windownumberrandom.title("تولید تصادفی")

tk.Label(windownumberrandom, text="تعداد رقم ").grid(row=1, column=2)
numEntrytedadadad = tk.Entry(windownumberrandom)
numEntrytedadadad.grid(row=1, column=1)

tk.Label(windownumberrandom, text=":عدد تصادفی تولید شده").grid(row=3, column=4)
adadtasadofi = tk.Label(windownumberrandom, text="")
adadtasadofi.grid(row=3, column=1)

tk.Label(windownumberrandom, text=":مجموعه ارقام").grid(row=4, column=4)
jamadad = tk.Label(windownumberrandom, text="")
jamadad.grid(row=4, column=1)

btn = tk.Button(windownumberrandom, text="تولید عدد ", command=tolid_adad)
btn.grid(row=2, column=1)

btn1 = tk.Button(windownumberrandom, text="پاک کردن", command=pakkardn)
btn1.grid(row=2, column=2)

# در این کد دو دکمه وجود دارد که یکی از ان دوتا برای به دست اوردن اعداد تصادفی و مجمع ارقام اعداد تصادفی است
# دیگری برای پاک کردن به درد می خورد
windownumberrandom.mainloop()

# در مجموع این کد برای به دست اوردن اعداد تصادفی و به دست اوردن مجموع ان است