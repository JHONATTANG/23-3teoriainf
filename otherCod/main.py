
from mainFrame import MainFrame
from tkinter import Frame, Label,Tk, Button, Scale, StringVar



def main():

    ventana = Tk()
    ventana.title("Teoría de la información")
    ventana.geometry("600x370")
    ventana.configure(background="#0080FF")

    app= MainFrame(ventana)
    app.mainloop()


if __name__=="__main__":
    main()