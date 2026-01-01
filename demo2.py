import tkinter as tk
root=tk.Tk()
root.title("example")
root.geometry("400x200")


def calculate_grade():
    
        m1 = float(e1.get())
        m2 = float(e2.get())
        m3 = float(e3.get())

        if m1 < 0 or m2 < 0 or m3 < 0:
            raise ValueError

        total = m1 + m2 + m3
        average = total / 3

        if average >= 75:
            grade = "A"
        elif average >= 60:
            grade = "B"
        elif average >= 50:
            grade = "C"
        elif average >= 35:
            grade = "D"
        else:
            grade = "Fail"

        total_var.set(f"{total:.2f}")
        avg_var.set(f"{average:.2f}")
        grade_var.set(grade)
  

def clear_fields():
    e1.delete(0, tk.END)
    e2.delete(0, tk.END)
    e3.delete(0, tk.END)
    total_var.set("")
    avg_var.set("")
    grade_var.set("")
    
l=tk.Label(root,text="   Student Grade Calculator  ",font=("Arial",20),fg="blue")
l.pack(padx=10,pady=10)
frame=tk.Frame(root)
frame.pack()
l1=tk.Label(frame,text="Enter sub1 marks:")
e1=tk.Entry(frame)
l2=tk.Label(frame,text="Enter sub2 marks:")
e2=tk.Entry(frame)
l3=tk.Label(frame,text="Enter sub3 marks:")
e3=tk.Entry(frame)
l1.grid( row=0,column=0, padx=10,pady=10)
e1.grid( row=0,column=1, padx=10,pady=10)
l2.grid( row=1,column=0, padx=10,pady=10)
e2.grid( row=1,column=1, padx=10,pady=10)
l3.grid( row=2,column=0, padx=10,pady=10)
e3.grid( row=2,column=1, padx=10,pady=10)
btn1=tk.Button(frame,text="calculate",fg="white",bg="green", command=calculate_grade)
btn2=tk.Button(frame,text="clear",fg="white",bg="red",command=clear_fields)
btn1.grid(row=3,column=0, padx=10,pady=10)
btn2.grid(row=3,column=1,padx=15,pady=15)
total_var = tk.StringVar()
avg_var = tk.StringVar()
grade_var = tk.StringVar()

l4=tk.Label(frame,text="Total marks:")
e4=tk.Entry(frame,textvariable=total_var)
l5=tk.Label(frame,text="Average:")
e5=tk.Entry(frame,textvariable=avg_var)
l6=tk.Label(frame,text="Grade:")
e6=tk.Entry(frame,textvariable=grade_var)
l4.grid( row=4,column=0, padx=10,pady=10)
e4.grid( row=4,column=1, padx=10,pady=10)
l5.grid( row=5,column=0, padx=10,pady=10)
e5.grid( row=5,column=1, padx=10,pady=10)
l6.grid( row=6,column=0, padx=10,pady=10)
e6.grid( row=6,column=1, padx=10,pady=10)


tk.mainloop()
