import tkinter
from tkinter import *
from tkinter import messagebox
import tkinter as tk

window = Tk()
window.title("Bank Misr")
window.geometry("700x500")
window.configure(bg="white")

try:
    logo = PhotoImage(file="bank_misr.png")
    back_l1 = Label(window, image=logo,bg="white")
    back_l1.place(x=0, y=0, relwidth=1, relheight=1)
except:
    pass 

l1 = Label(text="Welcome to Bank Misr", font=("Arial", 16), background="#E6E6FA")
l1.pack(pady=10)

F1 = Frame(window, padx=10, pady=10, bg="white")
F1.pack(pady=5)

l2 = Label(F1, text="Personal Loan", bg="#E6E6FA", font=("Arial", 14))
l2.pack()

f_name = Frame(window, bg="white")
f_name.pack(pady=5)
l3 = Label(f_name, text="Enter your name:", bg="#E6E6FA", font=("Arial", 12), width=20)
l3.pack(side="left", padx=10)
e1 = Entry(f_name, bd=5, width=30)
e1.pack(side="left", padx=10)

f_program = Frame(window,bg="white")
f_program.pack(pady=5)
l4 = Label(f_program, text="Enter loan program:", bg="#E6E6FA", font=("Arial", 12), width=20)
l4.pack(side="left", padx=10)
e2 = Entry(f_program, bd=5, width=30)
e2.pack(side="left", padx=10)

f_amount = Frame(window, bg="white")
f_amount.pack(pady=5)
l5 = Label(f_amount, text="Enter the loan amount:", bg="#E6E6FA", font=("Arial", 12), width=20)
l5.pack(side="left", padx=10)
e3 = Entry(f_amount, bd=5, width=30)
e3.pack(side="left", padx=10)

selected_year = tk.IntVar()
selected_year.set(0)
year_list = [1, 3, 5, 7]

f_years = Frame(window, bg="white")
f_years.pack(pady=5)
l6 = Label(f_years, text="Select number of years:", bg="#E6E6FA", font=("Arial", 12), width=20)
l6.pack(side="left", padx=10)
year_menu = tk.OptionMenu(f_years, selected_year, *year_list)
year_menu.config(width=28,activebackground='red')
year_menu.pack(side="left", padx=10)

def Fixed_interest():
    try:
        x = int(e3.get())
        m = selected_year.get() 
        if m not in year_list:
            messagebox.showerror("Input Error", "Please select valid number of years.")
            selected_year.set(0)
            return
        if m == 1:
            interest = 13.76
        elif m == 3:
            interest = 14.06
        elif m == 5:
            interest = 14.87
        elif m == 7:
            interest = 15.71 
        result = x * interest / 100
        total_interest = result * m
        total_loan = x + total_interest
        monthly_installment = total_loan / (m * 12)
        result_message = (
            f"Annual interest: {result:.2f}\n"
            f"Total interest: {total_interest:.2f}\n"
            f"Total loan: {total_loan:.2f}\n"
            f"Monthly installment: {monthly_installment:.2f}"
        )
        messagebox.showinfo("Loan details", result_message)
    except ValueError:
        messagebox.showerror("Input Error", "Please enter a valid loan amount.")

def clear():
    e1.delete(0, 'end')
    e2.delete(0, 'end')
    e3.delete(0, 'end')
    selected_year.set(0)

f_buttons1 = Frame(window, bg="white")
f_buttons1.pack(pady=10)
b1 = Button(f_buttons1, text="Exit", padx=20, pady=10, bg="#FFD6D6", fg="black", command=window.destroy, activebackground='red')
b1.pack(side="left", padx=20)
b3 = Button(f_buttons1, text="Calculate", padx=20, pady=10, bg="#FFD6D6", fg="black", command=Fixed_interest, activebackground='red')
b3.pack(side="left", padx=20)

f_buttons2 = Frame(window, bg="white")
f_buttons2.pack(pady=5)
b2 = Button(f_buttons2, text="Clear", padx=20, pady=10, bg="#FFD6D6", fg="black", command=clear, activebackground='red')
b2.pack(side="left", padx=20)

window.mainloop()
