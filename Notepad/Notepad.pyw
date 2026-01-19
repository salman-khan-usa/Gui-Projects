from tkinter import *
import tkinter.messagebox as tmsg
from tkinter.filedialog import askopenfilename,asksaveasfilename
import os


def New():
    T.delete(1.0,END)
    root.title("Untitled - Notepad")

def openf():
    file_path = askopenfilename(defaultextension=".txt",
                                filetypes=[("Text Document",'*.txt'),("All Files","*.*")])
    if file_path:
        root.title(os.path.basename(file_path)+ ' - NOtepad')
        with open(file_path,'r') as f:
            T.delete(1.0,END)
            T.insert(1.0,f.read())


def save():
    folder_path =  'C:/Users/salma/chapter 2 of career Python/GUI(tkinter)'
    filename = input('Write Your File name')  
    file_path = os.path.join(folder_path, filename)

    try:
        with open(file_path, "w") as file:
            file.write(T.get(1.0, END))
        root.title(os.path.basename(file_path) + " - Notepad")
        print("File saved successfully!")
    except Exception as e:
        print("Error saving file:", e)

def copy():
    root.clipboard_clear()
    selected_text = T.get(SEL_FIRST, SEL_LAST)
    root.clipboard_append(selected_text)

def paste():
    try:
        cursor_pos = T.index(INSERT)
        T.insert(cursor_pos, root.clipboard_get())
    except:
        pass

def rate():
    value = tmsg.askquestion("Rating","You used our NotePad,was your experience good?")
    if(value=='yes'):
        msg = "Thanks,We Are Happy You Liked"

    else:
        msg ="sorry,well try to improve"
    tmsg.showinfo("Experience",msg)    


def info():
    tmsg.showinfo("Properties","Created By Salman Khan age 16. Date: 22nd july 2025")
    


root = Tk()
root.geometry('1000x800')
root.maxsize(1000,800)
root.title("NotePad")

#Creating scrollbar
scrol = Scrollbar(root,width=20)
scrol.pack(side=RIGHT,fill=Y)

#Creating text space
T = Text(root,yscrollcommand=scrol.set,font=('Arial',10))
T.pack(expand=TRUE,fill=BOTH)

scrol.config(command=T.yview)


#Menu Bar

Mainmenue = Menu(root)
m1 = Menu(Mainmenue,tearoff=0)
m1.add_cascade(label="New",command=New)
m1.add_cascade(label='Open',command=openf)
m1.add_separator()
m1.add_cascade(label="save",command=save)
Mainmenue.add_cascade(label='File',menu=m1)
root.config(menu=Mainmenue)

m2 = Menu(Mainmenue,tearoff=0)
m2.add_cascade(label='copy',command=copy)
m2.add_cascade(label='paste',command=paste)
m2.add_cascade(label='Exit',command=exit)
Mainmenue.add_cascade(label='Edit',menu=m2)
root.config(menu=Mainmenue)


m3 = Menu(Mainmenue,tearoff=0)
m3.add_cascade(label="Rate",command=rate)
m3.add_cascade(label='Info',command=info)
Mainmenue.add_cascade(label='More',menu=m3)
root.config(menu=Mainmenue)







root.mainloop()