# import tkinter 
# top = tkinter.Tk() 
# # Code to add widgets will go here... 
# top.mainloop()

# import tkinter as tk
# # from tkinter import tkMessageBox
# top = tk.Tk() 
# def helloCallBack(): 
#    tk.showinfo( "Hello Python", "Hello World") 
# B = tk.Button(top, text ="Hello", command = helloCallBack) 
# B.pack() 
# top.mainloop()

from tkinter import *
import tkinter as tk

# top = tk.Tk()
# checkvar1 = IntVar()
# checkvar2 = IntVar()
# C1 = Checkbutton(top,text="Music",variable = checkvar1, onvalue = 1, offvalue = 0,height =5,width =20)
# C2 = Checkbutton(top,text="Video",variable = checkvar2, onvalue = 1, offvalue = 0,height =5,width =20)
# C1.pack() 
# C2.pack() 
# top.mainloop() 

# # from Tkinter import * 
# # import tkMessageBox 
# # import Tkinter 
 
# top = Tk() 
 
# mb=  Menubutton ( top, text="condiments", relief=RAISED ,height =5,width =20) 
# mb.grid() 
# mb.menu =  Menu ( mb, tearoff = 0 ) 
# mb["menu"] =  mb.menu 
 
# mayoVar = IntVar() 
# ketchVar = IntVar() 
 
# mb.menu.add_checkbutton ( label="mayo", 
#                           variable=mayoVar ) 
# mb.menu.add_checkbutton ( label="ketchup", 
#                           variable=ketchVar ) 

# mb.pack() 
# top.mainloop()

def donothing(): 
   filewin = Toplevel(root) 
   button = Button(filewin, text="Do nothing button") 
   button.pack() 
    
root = Tk() 
menubar = Menu(root) 
filemenu = Menu(menubar, tearoff=0) 
filemenu.add_command(label="New", command=donothing) 
filemenu.add_command(label="Open", command=donothing) 
filemenu.add_command(label="Save", command=donothing) 
filemenu.add_command(label="Save as...", command=donothing) 
filemenu.add_command(label="Close", command=donothing) 
 
filemenu.add_separator() 
 
filemenu.add_command(label="Exit", command=root.quit) 
menubar.add_cascade(label="File", menu=filemenu) 
editmenu = Menu(menubar, tearoff=0) 
editmenu.add_command(label="Undo", command=donothing) 
 
editmenu.add_separator() 
 
editmenu.add_command(label="Cut", command=donothing) 
editmenu.add_command(label="Copy", command=donothing) 
editmenu.add_command(label="Paste", command=donothing) 
editmenu.add_command(label="Delete", command=donothing) 
editmenu.add_command(label="Select All", command=donothing) 
 
menubar.add_cascade(label="Edit", menu=editmenu) 
helpmenu = Menu(menubar, tearoff=0) 
helpmenu.add_command(label="Help Index", command=donothing) 
helpmenu.add_command(label="About...", command=donothing) 
menubar.add_cascade(label="Help", menu=helpmenu) 
 
root.config(menu=menubar) 
root.mainloop()