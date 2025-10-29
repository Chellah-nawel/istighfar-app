from tkinter import * 

count=0

window = Tk()
window.geometry("330x420")
window.title("ISTIGHFAR")
window.config(background="#D6ACE2")

def click():
    global count
    count+=1
    label2.config(text=count)

photo =PhotoImage(file="picture.png")
photo = photo.subsample(3, 3)

label=Label(window,
            text= "💜 الإستغفار ينفع، يدفع، يرفع، يشفع",
            font=("Ariel", 15, "bold"),
            bg="#EA9FC8",
            fg="#4A0B5B",
            relief="solid",
            bd=2,
            image=photo,
            padx=15,
            pady=15,
            compound="bottom"
            )

label.place(x=25,y=50)

button=Button(window, text="أستغفر الله")
button.config(font=("Ariel", 20, "bold"))
button.config(background="#4A0B5B")
button.config(foreground="#EA9FC8")
button.config(activebackground="#9C0558")
button.config(activeforeground="#410356")
button.config(command=click)

button.place(x=100,y=120)

label2=Label(window,
             text=count,
             font=('Ariel', 10),
             bg="#EA9FC8",
             fg="#4A0B5B"
             )

label2.place(x=150,y=95)

window.mainloop()