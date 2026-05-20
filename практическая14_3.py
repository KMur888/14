from tkinter import *
from tkinter import messagebox

class Restaurant():
    def __init__(self, restaurant_name, cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type

class IceCreamStand(Restaurant):
    def __init__(self, restaurant_name, cuisine_type, flavors, types, location, worktime):
        super().__init__(restaurant_name, cuisine_type)
        self.flavors = flavors
        self.types = types
        self.location = location
        self.worktime = worktime

flavors_list = ["пломбир", "крем брюле", "шоколадное", "клубничное", "фисташковое"]
types_list = ["эскимо", "в вафельном стаканчике", "в рожке"]
newRestaurant = IceCreamStand("Отмороженое", "Кафе-мороженое", flavors_list, types_list, "Санкт-Петербург", "с 10 до 22")

root = Tk()
root['bg'] = '#f0f0f0'
root.title('Управление кафе-мороженым')
root.geometry('900x750')
root.resizable(width=False, height=False)

frame = Frame(root, relief='groove', bd=5, bg='white', padx=20, pady=10)
frame.place(x=10, y=10, width=330, height=650)

title = Label(frame, text='Виды мороженого', bg='white', font=('Arial', 14, 'bold'))
title.pack(pady=10)

flavors_listbox = Listbox(frame, height=18, font=('Arial', 11), bg='#f9f9f9', relief='groove', bd=2)
flavors_listbox.pack(fill='both', expand=True, padx=10, pady=10)

for flavor in flavors_list:
    flavors_listbox.insert(END, flavor)

entry = Entry(frame, font=('Arial', 11))
entry.pack(fill='x', pady=5)

def add_flavor():
    new = entry.get()
    if new:
        flavors_list.append(new)
        flavors_listbox.insert(END, new)
        entry.delete(0, END)

def delete_flavor():
    delete = entry.get()
    if delete:
        flavors_list.remove(delete)
        flavors_listbox.delete(0, END)
    for flavor in flavors_list:
        flavors_listbox.insert(END, flavor)
    entry.delete(0, END)

def check_flavor():
    text = entry.get()
    if text in flavors_list:
        messagebox.showinfo("Результат", "Есть в наличии!")
    else:
        messagebox.showinfo("Результат", "Нет в наличии!")
    entry.delete(0, END)

button_frame = Frame(frame)
button_frame.pack(pady=10)

btn_add = Button(button_frame, text='Добавить', command=add_flavor, width=10)
btn_add.pack(side=LEFT, padx=5)

btn_delete = Button(button_frame, text='Удалить', command=delete_flavor, width=10)
btn_delete.pack(side=LEFT, padx=5)

btn_check = Button(button_frame, text='Проверить', command=check_flavor, width=10)
btn_check.pack(side=LEFT, padx=5)




frame1 = Frame(root, relief='groove', bd=5, bg='white', padx=20, pady=10)
frame1.place(x=560, y=10, width=330, height=650)

title1 = Label(frame1, text='Типы мороженого', bg='white', font=('Arial', 14, 'bold'))
title1.pack(pady=10)

types_listbox = Listbox(frame1, height=18, font=('Arial', 11), bg='#f9f9f9', relief='groove', bd=2)
types_listbox.pack(fill='both', expand=True, padx=10, pady=10)

for t in types_list:
    types_listbox.insert(END, t)

entry1 = Entry(frame1, font=('Arial', 11))
entry1.pack(fill='x', pady=5)

def add_type():
    new = entry1.get()
    if new:
        types_list.append(new)
        types_listbox.insert(END, new)
        entry1.delete(0, END)

def delete_type():
    delete = entry1.get()
    if delete:
        types_list.remove(delete)
        types_listbox.delete(0, END)
    for type in types_list:
        types_listbox.insert(END, type)
    entry1.delete(0, END)

def check_type():
    text = entry1.get()
    if text in types_list:
        messagebox.showinfo("Результат", "Есть в наличии!")
    else:
        messagebox.showinfo("Результат", "Нет в наличии!")
    entry1.delete(0, END)

button_frame1 = Frame(frame1)
button_frame1.pack(pady=10)

btn_add1 = Button(button_frame1, text='Добавить', command=add_type, width=10)
btn_add1.pack(side=LEFT, padx=5)

btn_delete1 = Button(button_frame1, text='Удалить', command=delete_type, width=10)
btn_delete1.pack(side=LEFT, padx=5)

btn_check1 = Button(button_frame1, text='Проверить', command=check_type, width=10)
btn_check1.pack(side=LEFT, padx=5)



info_frame = Frame(root, relief='groove', bd=5, bg='white', padx=5, pady=10)
info_frame.place(x=350, y=10, width=200, height=650)

info_title = Label(info_frame, text='Информация', bg='white', font=('Arial', 14, 'bold'))
info_title.pack(pady=10)

info_text = Text(info_frame, height=20, font=('Arial', 11), bg='#f9f9f9', relief='groove', bd=2)
info_text.pack(fill='both', expand=True, padx=10, pady=10)

def update_info():
    info_text.delete(1.0, END)
    info_text.insert(END, f"Название: \n{newRestaurant.restaurant_name}\n\n")
    info_text.insert(END, f"Кухня: \n{newRestaurant.cuisine_type}\n\n")
    info_text.insert(END, f"Город: \n{newRestaurant.location}\n\n")
    info_text.insert(END, f"Время работы: \n{newRestaurant.worktime}\n\n")


info_button_frame = Frame(info_frame)
info_button_frame.pack(pady=10)

btn_update = Button(info_button_frame, text='Обновить', command=update_info, width=15)
btn_update.pack(padx=5)



root.mainloop()