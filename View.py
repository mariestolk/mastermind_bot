from tkinter import *
from PIL import ImageTk,Image  

root = Tk()
root.title('MasterMindBot')

# Start View in fullscreen mode.
class FullScreenApp(object):
    
    def __init__(self, master):
        self.master=master
        pad=3
        self._geom='200x200+0+0'
        master.geometry("{0}x{1}+0+0".format(
            master.winfo_screenwidth()-pad, master.winfo_screenheight()-pad))
        master.bind('<Escape>',self.toggle_geom)            
    
    def toggle_geom(self):
        geom=self.master.winfo_geometry()
        print(geom,self._geom)
        self.master.geometry(self._geom)
        self._geom=geom

# Side bar with 'Turn' on top, and in the column beneath it turns 1 to 10 are displayed.


canvas = Canvas(root, width = 300, height = 300)  
canvas.place(relx=0.5,rely=0.5)
canvas.place(anchor=NW)

# Creates red circle.
red = Image.open("colors/red.png")
red = red.resize((25,25), Image.ANTIALIAS)
red = ImageTk.PhotoImage(red)
canvas.create_image(200, 100, anchor=CENTER, image=red)

e = Entry(root, width = 25, borderwidth = 7, )
e.pack(anchor=CENTER)

def myClick():
    myLabel = Label(root, text=e.get())
    myLabel.place(relx=0.5,rely=0.5)

button = Button(root, text = "Make A Guess!", padx = 50, pady = 10, command = myClick)
button.pack(anchor=S)

FullScreenApp(root)
root.mainloop()