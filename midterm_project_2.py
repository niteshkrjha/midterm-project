# import
from tkinter import *
from PIL import ImageTk, Image
import pandas as pd

# --------------------
# Window setup
# --------------------
window = Tk()
window.title('CCSU Mobile App')
window.geometry("550x550")
window.resizable(0, 0)
window.configure(bg='light blue')
# --------------------
# Make white in logo transparent and show it
# --------------------
img = Image.open('logo1.png')
# Pillow>=10 changed ANTIALIAS; this keeps it compatible
try:
    img = img.resize((100, 100), Image.Resampling.LANCZOS)
except AttributeError:
    img = img.resize((100, 100), Image.ANTIALIAS)

img = img.convert("RGBA")
img = img.resize((100, 100), Image.Resampling.LANCZOS)
data = img.getdata()

newData = []
# for item in data:
# # if pixel is white, make it transparent; else keep it
#     if item[:3] == (255, 255, 255):
#         newData.append((255, 255, 255, 0))
# else:
#     newData.append(item)
# img.putdata(newData)
# img.save("logo1.png")
# logo = Image.open("logo1.png")
logo = ImageTk.PhotoImage(img)
logoLabel = Label(window, image=logo, bg='light blue')
logoLabel.place(x=1, y=10)
# --------------------
data = pd.read_csv("CCSU_Fall_2026_Academic_Calendar.csv")
# Label used to display results
lb = Label(window, justify="left", bg="light blue", anchor="w", fg="black")
lb.place(x=130, y=150)


# --------------------
# button 1: calendar
def calender():
    df = pd.DataFrame(data, columns=['CalendarDate'])
    selected_rows = df[~df['CalendarDate'].isnull()]
    lb.config(text=selected_rows.to_string(index=False))
    lb.place(x=130, y=150)


# button 2: buildings
def building():
    df = pd.DataFrame(data, columns=['Buildings'])
    selected_rows = df[~df['Buildings'].isnull()]
    lb.config(text=selected_rows.to_string(index=False))
    lb.place(x=130, y=150)


# --------------------
# button 3: faculty
def faculty():
    df = pd.DataFrame(data, columns=['FacultyName'])
    selected_rows = df[~df['FacultyName'].isnull()]
    lb.config(text=selected_rows.to_string(index=False))
    lb.place(x=130, y=150)


# --------------------
button1 = Button(window, text='Calender', command=calender, bg="light green")
button1.place(x=50, y=115)
button2 = Button(window, text='Buildings', command=building, bg="light green")
button2.place(x=150, y=115)
button3 = Button(window, text='Faculty', command=faculty, bg="light green")
button3.place(x=250, y=115)
window.mainloop()
