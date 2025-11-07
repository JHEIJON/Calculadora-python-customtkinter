import customtkinter as ctk
import tkinter.ttk as ttk
import csv

 
root = ctk.CTk()
root.geometry('500x600')
root.title('Formulário')

head_frame = ctk.CTkFrame(root, width=400, height=300, fg_color='transparent')
head_frame.pack(pady=10)
head_frame.pack_propagate(False)

heading_lb = ctk.CTkLabel(head_frame, text='Student Registration System', font=('Bold', 13))
heading_lb.pack(fill=ctk.X, pady=5)

student_id_lb = ctk.CTkLabel(head_frame, text='Student ID:', font=('Bold', 10))
student_id_lb.place(x=0, y=50)

student_id = ctk.CTkEntry(head_frame, font=('Bold', 10), width=180)
student_id.place(x=110, y=50)

student_name_lb = ctk.CTkLabel(head_frame, text='Student Name:', font=('Bold', 10))
student_name_lb.place(x=0, y=100)

student_name = ctk.CTkEntry(head_frame, font=('Bold', 10), width=180)
student_name.place(x=110, y=100)

student_email_lb = ctk.CTkLabel(head_frame, text='Student E-Mail:', font=('Bold', 10))
student_email_lb.place(x=0, y=150)

student_email = ctk.CTkEntry(head_frame, font=('Bold', 10), width=180)
student_email.place(x=110, y=150)

student_course_lb = ctk.CTkLabel(head_frame, text='Student Course:', font=('Bold', 10))
student_course_lb.place(x=0, y=200)

student_course = ctk.CTkEntry(head_frame, font=('Bold', 10), width=180)
student_course.place(x=110, y=200)

def register():
    student_id_val = student_id.get()
    student_name_val = student_name.get()
    student_email_val = student_email.get()
    student_course_val = student_course.get()

    try:
        with open('students.csv', 'r') as file:
            pass
    except FileNotFoundError:
        with open('students.csv', 'w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(['Id', 'Name', 'Email', 'Courses'])

    with open('students.csv', 'a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([student_id_val, student_name_val, student_email_val, student_course_val])

    read_records()

resgister_btn = ctk.CTkButton(head_frame, text='Register', font=('Bold', 12), width=90, command=register)
resgister_btn.place(x=0, y=250)

def select_record(event):
    selected = record_table.focus()
    values = record_table.item(selected, 'values')

    student_id.delete(0, ctk.END)
    student_id.insert(0, values[0])
    student_name.delete(0, ctk.END)
    student_name.insert(0, values[1])
    student_email.delete(0, ctk.END)
    student_email.insert(0, values[2])
    student_course.delete(0, ctk.END)
    student_course.insert(0, values[3])

def update():
    selected = record_table.focus()
    if not selected:
        return
    values = record_table.item(selected, 'values')

    student_id_val = student_id.get()
    student_name_val = student_name.get()
    student_email_val = student_email.get()
    student_course_val = student_course.get()

    with open('students.csv', 'r') as file:
        reader = csv.reader(file)
        rows = list(reader)

    for i, row in enumerate(rows):
        if row[0] == values[0]:
            rows[i] = [student_id_val, student_name_val, student_email_val, student_course_val]
            break

    with open('students.csv', 'w', newline='') as file:
        writer = csv.writer(file)
        writer.writerows(rows)

    read_records()

update_btn = ctk.CTkButton(head_frame, text='Update', font=('Bold', 12), width=90, command=update)
update_btn.place(x=100, y=250)

def clear():
    student_id.delete(0, ctk.END)
    student_name.delete(0, ctk.END)
    student_email.delete(0, ctk.END)
    student_course.delete(0, ctk.END)

clear_btn = ctk.CTkButton(head_frame, text='Clear', font=('Bold', 12), width=90, fg_color='dark green', hover_color='green', command=clear)
clear_btn.place(x=210, y=250)

def delete():
    selected = record_table.focus()
    if not selected:
        return
    values = record_table.item(selected, 'values')

    with open('students.csv', 'r') as file:
        reader = csv.reader(file)
        rows = list(reader)

    for i, row in enumerate(rows):
        if row[0] == values[0]:
            rows.pop(i)
            break

    with open('students.csv', 'w', newline='') as file:
        writer = csv.writer(file)
        writer.writerows(rows)

    read_records()
delete_btn = ctk.CTkButton(head_frame, text='Delete', font=('Bold', 12), width=90, fg_color='dark red', hover_color='red', command=delete)
delete_btn.place(x=310, y=250)


search_bar_frame = ctk.CTkFrame(root,  width=400, height=50, fg_color='transparent')
search_bar_frame.pack(pady=0)
search_bar_frame.propagate(False)

search_lb = ctk.CTkLabel(search_bar_frame, text='Search Student By ID: ', font=('Bold', 10))
search_lb.pack(anchor=ctk.W)

def search():
    search_id = search_entry.get()

    if not search_id:
        read_records()
        return

    for row in record_table.get_children():
        record_table.delete(row)

    with open('students.csv', 'r') as file:
        reader = csv.reader(file)
        for row in reader:
            if row[0] == 'Id':
                continue
            if search_id in row[0]:
                record_table.insert('', 'end', values=row)

search_entry = ctk.CTkEntry(search_bar_frame, font=('Bold', 10))
search_entry.pack(anchor=ctk.W)
search_entry.bind('<KeyRelease>', lambda event: search())

record_frame = ctk.CTkFrame(root, width=400, height=200)
record_frame.pack(pady=10)
record_frame.pack_propagate(False)

record_lb = ctk.CTkLabel(record_frame, text='Select Record for Delete or Update', font=('Bold', 13))
record_lb.pack(fill=ctk.X)

record_table = ttk.Treeview(record_frame)
record_table.pack(fill=ctk.X, pady=5)
record_table.bind('<<TreeviewSelect>>', select_record)

record_table['column'] = ['Id', 'Name', 'Email', 'Courses']

record_table.column('#0', anchor=ctk.W, width=0, stretch=ctk.NO)

record_table.column('Id', anchor=ctk.W, width=50)
record_table.column('Name', anchor=ctk.W, width=100)
record_table.column('Email', anchor=ctk.W, width=150)
record_table.column('Courses', anchor=ctk.W, width=100)

def read_records():
    for row in record_table.get_children():
        record_table.delete(row)

    try:
        with open('students.csv', 'r') as file:
            reader = csv.reader(file)
            for row in reader:
                if row[0] == 'Id':
                    continue
                record_table.insert('', 'end', values=row)
    except FileNotFoundError:
        pass

read_records()
root.mainloop()
