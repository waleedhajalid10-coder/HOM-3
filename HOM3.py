from tkinter import*
import time
from datetime import datetime

mw=Tk()
mw.title('waleed')
mw.geometry("500x300")


def update_time():
    current_date = time.strftime("%d-%m-%Y     %I:%H:%p")   # التاريخ
    # current_clock = time.strftime("%I:%H:%p")  # الوقت

    date_label.config(text=current_date)
    # time_label.config(text=current_clock)

    mw.after(1000, update_time) 
date_label = Label(mw, font=("Arial", 20), fg="green")
date_label.pack(pady=15,padx=100,side=BOTTOM)

time_label = Label(mw, font=("Arial", 24), fg="blue")
time_label.pack(pady=10
                ,padx=100,side=BOTTOM)

update_time()

mw.mainloop()