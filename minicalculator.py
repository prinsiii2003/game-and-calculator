from tkinter import*
def click(event):
    global scval#global bne se isko kahi v updatekr skte
    text=event.widget.cget("text")#ye bo bton dega jis pr click hua h, .cget func ek wiget k atribute k valueretun krta h jese-btn,lbe,entry aadi ki txt,bg,fg
    print(text)

    if text=="=":
        if scval.get().isdigit():
            scval=int(scval.get())
        else:
            value=eval(screen.get())#evlute krta string m 2x5 10 dega
        scval.set(value)
        screen.update()
    elif text=="C":
        scval.set("")
        screen.update()
    else:
        scval.set(scval.get()+text)#scval set m jo pehle thi usko get kr k text m add kiya
        screen.update()#isse screen bo values aygi jo press ki h
top=Tk()
top.title("calculator")
top.geometry("1200x1200")

scval=StringVar()
scval.set("")

title=(Label(text="Mini Project of Calculator",font=("helvetica 38 bold")))
title.pack(pady=5)

screen=(Entry(textvar=scval,borderwidth=5,relief="sunken",font=("arial 24 bold")))
screen.pack(pady=10)

f=(Frame(top,bg="grey"))

btn=Button(f,text="^",font=("arial 26 bold"))
btn.pack(padx=8,pady=8,side=RIGHT)
btn.bind("<Button-1>",click)

b12=Button(f,text="C",font=("arial 26 bold"))
b12.pack(padx=8,pady=8,side=RIGHT)
b12.bind("<Button-1>",click)
b1=Button(f,text="9",font=("arial 26 bold"))
b1.pack(padx=8,pady=8,side=RIGHT)
b1.bind("<Button-1>",click)#bind krne se ye function call ho jyga

b2=Button(f,text="8",font=("arial 26 bold"))
b2.pack(padx=8,pady=8,side=RIGHT)
b2.bind("<Button-1>",click)

b3=Button(f,text="7",font=("arial 26 bold"))
b3.pack(padx=8,pady=8,side=RIGHT)
b3.bind("<Button-1>",click)

f.pack()

f=(Frame(top,bg="grey"))

b17=Button(f,text="*",font=("arial 26 bold"))
b17.pack(padx=6,pady=8,side=RIGHT)
b17.bind("<Button-1>",click)
btn=Button(f,text="AC",font=("arial 26 bold"))
btn.pack(padx=6,pady=8,side=RIGHT)
btn.bind("<Button-1>",click)
b4=Button(f,text="6",font=("arial 26 bold"))
b4.pack(padx=6,pady=8,side=RIGHT)
b4.bind("<Button-1>",click)
b5=Button(f,text="5",font=("arial 26 bold"))
b5.pack(padx=7,pady=8,side=RIGHT)
b5.bind("<Button-1>",click)
b6=Button(f,text="4",font=("arial 26 bold"))
b6.pack(padx=6,pady=8,side=RIGHT)
b6.bind("<Button-1>",click)
f.pack()

f=(Frame(top,bg="grey"))

b18=Button(f,text="()",font=("arial 26 bold"))
b18.pack(padx=7,pady=8,side=RIGHT)
b18.bind("<Button-1>",click)
btn1=Button(f,text="MC",font=("arial 18 bold"))
btn1.pack(padx=7,pady=8,side=RIGHT)
btn1.bind("<Button-1>",click)
b7=Button(f,text="3",font=("arial 26 bold"))
b7.pack(padx=7,pady=8,side=RIGHT)
b7.bind("<Button-1>",click)
b8=Button(f,text="2",font=("arial 26 bold"))
b8.pack(padx=7,pady=8,side=RIGHT)
b8.bind("<Button-1>",click)
b9=Button(f,text="1",font=("arial 26 bold"))
b9.pack(padx=7,pady=8,side=RIGHT)
b9.bind("<Button-1>",click)
f.pack()

f=(Frame(top,bg="grey"))

b16=Button(f,text="/",font=("arial 26 bold"))
b16.pack(padx=10,pady=8,side=RIGHT)
b16.bind("<Button-1>",click)
b10=Button(f,text="=",font=("arial 26 bold"))
b10.pack(padx=8,pady=8,side=RIGHT)
b10.bind("<Button-1>",click)
b11=Button(f,text="0",font=("arial 26 bold"))
b11.pack(padx=8,pady=8,side=RIGHT)
b11.bind("<Button-1>",click)
btn2=Button(f,text="00",font=("arial 26 bold"))
btn2.pack(padx=8,pady=8,side=RIGHT)
btn2.bind("<Button-1>",click)
btn3=Button(f,text=".",font=("arial 26 bold"))
btn3.pack(padx=7,pady=8,side=RIGHT)
btn3.bind("<Button-1>",click)
f.pack()

f=(Frame(top,bg="grey"))
b13=Button(f,text="+",font=("arial 26 bold"))
b13.pack(padx=5,pady=8,side=RIGHT)
b13.bind("<Button-1>",click)
b14=Button(f,text="-",font=("arial 26 bold"))
b14.pack(padx=5,pady=8,side=RIGHT)
b14.bind("<Button-1>",click)
b15=Button(f,text="%",font=("arial 26 bold"))
b15.pack(padx=6,pady=8,side=RIGHT)
b15.bind("<Button-1>",click)
btn=Button(f,text="{}",font=("arial 26 bold"))
btn.pack(padx=5,pady=8,side=RIGHT)
btn.bind("<Button-1>",click)
bton=Button(f,text="MR",font=("arial 20 bold"))
bton.pack(padx=5,pady=8,side=RIGHT)
bton.bind("<Button-1>",click)
f.pack()
top.mainloop()
