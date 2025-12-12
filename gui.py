import tkinter
from tkinter import *
from tkinter import messagebox
from tkinter import ttk
w=Tk()
w.title("Currency Converter")
w.geometry("400x400")
l2=Label(w,text="inter amount by(LE)",fg="black")
l2.pack()
e1=Entry(w,bd=2)
e1.pack()
l3=Label(w,text="select currency",fg="black")
l3.pack()
e2=ttk.Combobox(w,values=["dollar","euro","riyal"])
e2.pack()
e2.set("select currency")

def converter():
   x=int(e1.get())
   y=e2.get()
   if y=="dollar":
      output=x*30
   elif y=="euro":
      output=x*32
   elif y== "riyal":
      output=X*8
   else:
      messagebox.showerror("error!", "please inter amount")
   outlabel.config(text=output)
def clear():
   e1.delete(0,"end")
   e2.set(0)
f1=Frame(w)
f1.pack()
b1=Button(f1,text="convert",bg="green",activebackground="red",command=converter)
b1.pack(side="left")
b2=Button(f1,text="clear",bg="yellow",command=clear)
b2.pack(side="left")
b3=Button(w,text="exit",command=w.destroy,activebackground="red")
b3.pack()
outlabel=Label(w)
outlabel.pack()
w.mainloop()