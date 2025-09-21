import tkinter as tk
from tkinter import messagebox

def Calculate():
    kg=kg_var.get()
    m=m_var.get()

    message_label.config(text="", fg="red")

    if kg.strip() == "":
        message_label.config(text="Kilo alanı boş bırakılamaz.", fg="red")
        return

    try:
        kg = float(kg)

        if kg <= 0:
            raise ValueError("Kilo pozitif olmalı.")

    except (TypeError, ValueError):
        message_label.config(text="Kilo alanına string (yazı) girdiniz.", fg="red")

    if m.strip() == "":
        message_label.config(text="Boy alanı boş bırakılamaz.", fg="red")
        print("Boy: boş")
        return

    try:
        m = float(m)
        if m <= 0:
            raise ValueError("Boy pozitif olmalı.")

    except (TypeError, ValueError):
        message_label.config(text="Boy alanına string (yazı) girdiniz.", fg="red")
        return

    bmi=kg/((m/100)**2)
    result = f"BMI: {bmi:.2f} → "

    if bmi <= 18.5:
        result += "Zayıf"
    elif 18.5 < bmi < 24.9:
        result += "Normal"
    elif 24.9 <= bmi < 29.9:
        result += "Kilolu"
    elif 29.9 <= bmi < 34.9:
        result += "Obez"
    elif bmi >= 34.9:
        result += "Morbid obez"

    message_label.config(text=result, fg="green")


screen=tk.Tk()
screen.geometry("400x400")
screen.title("Welcome to My App")

kg_var=tk.StringVar()
m_var=tk.StringVar()

label=tk.Label(screen,text="Welcome to My App")
label.pack()

lblkg = tk.Label(screen, text='input your weight:')
lblkg.pack()
entkg = tk.Entry(screen,textvariable = kg_var, font=('calibre',10,'normal'))
entkg.pack()

lblm = tk.Label(screen, text='input your  height:')
lblm.pack()
entm = tk.Entry(screen, textvariable = m_var, font = ('calibre',10,'normal'))
entm.pack()

button= tk.Button(screen,text="Calculate",command=Calculate)
button.pack()

message_label = tk.Label(screen, text="", font=('calibre', 10, 'bold'))
message_label.pack()
screen.mainloop()