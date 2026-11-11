from tkinter import *
from tkinter import messagebox
from datetime import datetime

def mousepos(event):
    print(f'x -> {event.x}, y -> {event.y}')

def main():
    winmain = Tk()
    winmain.geometry('800x600')
    winmain.title('''Degrees Conversion programm done by most genius code enjoyer''')
    winmain.bind('<Button>', mousepos)

    temconlbl = Label(winmain, text = 'Temperature Conversion',
                      font = ('Times New Roman', 25))
    temconlbl.place(x=215,y=50)
    
    klvnbox1 = Text(winmain, width = 30, height = 2,
                    font = ('Times New Roman', 14))
    klvnbox1.place(x = 350, y = 150)
    klvnlbl1 = Label(winmain, text = 'Kelvin: ',
                     font  = ('Times New Roman', 16))
    klvnlbl1.place(x = 100, y = 150)
    clcsbox1 = Text(winmain, width = 30, height = 2,
                    font = ('Times New Roman', 14))
    clcsbox1.place(x = 350, y = 225)
    clcslbl1 = Label(winmain, text = 'Celsius: ',
                     font = ('Times New Roman', 16))
    clcslbl1.place(x = 100, y = 225)
    fahrbox1 = Text(winmain, width = 30, height = 2, 
                    font = ('Times New Roman', 14))
    fahrbox1.place(x = 350, y = 300)
    fahrlbl1 = Label(winmain, text = 'Fahrenheit: ',
                     font = ('Times New Roman', 16))
    fahrlbl1.place(x = 100, y = 300)
    
    resultbox1 = Text(winmain, width = 50, height = 3)
    resultbox1.place(x = 150, y = 375)
    
    calcbtn1 = Button(winmain, text ='Calculate',
                  command = quit)
    btn.place(x=300, y=300)
    
    clrbtn1 = Button(winmain, text = clear)
    
    


    
    winmain.mainloop()
main()