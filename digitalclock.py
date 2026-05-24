
from tkinter import*
from time import strftime #
top=Tk()
top.title("Digital Clock")
def time():
    string=strftime("%H:%M:%S %p \n %D")#hour,minute,second, p=am/pm, D=data mm/dd/yy
    l1.config(text=string)
    l1.after(1000,time)
l1=Label(font=("calibri",50,"bold"),background="yellow",foreground="black")
l1.pack(anchor="center")

time()
top.mainloop()

#
# import datetime
# x=datetime.datetime.now()#datetime module k andr daterime object h uske through now funtion ko call krege
# print(x)
