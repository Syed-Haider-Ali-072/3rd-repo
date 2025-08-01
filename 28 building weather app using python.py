from tkinter import *
from tkinter import ttk
import requests

def data_get():
    city = city_name.get()
    data = requests.get("https://api.openweathermap.org/data/2.5/weather?q="+city+"&appid=999c037992b424e8f3be2826c37d9c01").json()
    w_label1.config(text=data["weather"][0]["main"])
    wb_label1.config(text=data["weather"][0]["description"])
    temp_label1.config(text=str(int(data["main"]["temp"]-273.15)))
    per_label1.config(text=data["main"]["pressure"])
    
win = Tk()
win.title("Haidii")
win.config(bg = "blue")
win.geometry("500x570")

name_label = Label(win,text="Haidii Weather APP",
                   font=("Time New Roman",28,"bold"))

name_label.place(x=25,y=50,height=50,width=450)
city_name = StringVar()
list_name = ["Punjab","Sindh","Khyber Pakhtunkhwa","Balouchistan","Azad Kashmir","Gilgit Baltistan"]
com = ttk.Combobox(win,text="Haidii Weather APP",values=list_name,
                   font=("Time New Roman",20,"bold"),textvariable=city_name)
com.place(x=25,y=120,height=50,width=450)

w_label = Label(win,text="Weather Climate",
                   font=("Time New Roman",18))
w_label.place(x=25,y=260,height=50,width=210)

w_label1 = Label(win,text="",
                   font=("Time New Roman",18))
w_label1.place(x=250,y=260,height=50,width=210)


wb_label = Label(win,text="Weather Description",
                   font=("Time New Roman",17))
wb_label.place(x=25,y=330,height=50,width=210)

wb_label1 = Label(win,text="",
                   font=("Time New Roman",17))
wb_label1.place(x=250,y=330,height=50,width=210)

temp_label = Label(win,text="Temperature",
                   font=("Time New Roman",19))
temp_label.place(x=25,y=400,height=50,width=210)

temp_label1 = Label(win,text="",
                   font=("Time New Roman",19))
temp_label1.place(x=250,y=400,height=50,width=210)

per_label = Label(win,text="Pressure",
                   font=("Time New Roman",20))
per_label.place(x=25,y=470,height=50,width=210)

per_label1 = Label(win,text="",
                   font=("",20))
per_label1.place(x=250,y=470,height=50,width=210)

done_button = Button(win,text="Done",
                   font=("Time New Roman",20,"bold"),command=data_get)
done_button.place(y=190,height=50,width=100,x=200)

win.mainloop()

