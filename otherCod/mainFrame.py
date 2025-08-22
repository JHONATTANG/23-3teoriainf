from tkinter import Frame, Label, Button, Scale, StringVar, Entry
import serial
import matplotlib.pyplot as plt
import matplotlib.animation as animation
import numpy as np
import time
import sys
import threading
import tkinter as tk

class MainFrame(Frame):
    
    def __init__(self, master=None):
        super().__init__(master,width= 700, height=600,background="#0080FF")
        self.master=master
        self.master.protocol('WM_DELETE_WINDOW', self.askQuit)
        self.pack()
        time.sleep(1)
        self.msj = StringVar()
        
        self.widgets()
        self.isRun=True

       



    def askQuit(self):


        self.master.quit()
        self.master.destroy()




    def widgets(self):
        
        Label(self, text="Taller - Teoría de la información", font=("'Helvetica 18 bold", 30), fg="white", bg="#0080FF",justify= "center").place(x=13, y=0)
        Label(self,text="Escriba el Mensaje:",font=("Courier", 18),fg="white", bg="#0080FF").place(x=10, y=100)
        
        
        self.mensaje = Entry(self, bg="white",textvariable=self.msj).place(x=290, y=100, width=150, height=25)           


        Button(self, text="calcular", 
        command = self.tarea3,font=("Courier", 12), 
        fg="black",bg="white" ).place(x=480, y=90)
        
        
        
        


 
        
    def tarea3(self):
        palabra = str(self.msj.get()) 
        letras_dic = dict()  
        contador = 0 
        value = []
        values=[]
        key = []
        longitud= int(len(palabra))
        for letra in palabra: 
            if letra in letras_dic: 
                if letras_dic[letra] == 1: 
                    contador += 1 
                letras_dic[letra] += 1 
            else:
                letras_dic[letra] = 1 
        
        vector_ordenado = dict(sorted(letras_dic.items(), key=lambda x: x[1], reverse=True))
        i=0
         
        datas=[]
        for key, value in vector_ordenado.items():
            values= float(value)/(longitud)
            datas.append([i,key,'',round(values,4),0])
            i+=1
        
        
        Label(self,text="Estas son las probabilidades:",font=("Courier", 12),fg="white", bg="#0080FF").place(x=10, y=150)
        x=5
        tamaño = len(datas)
        y=0
        for i in range(tamaño):
            Label(self,text=datas[i][1]+": ",font=("Courier", 12),fg="white", bg="#0080FF").place(x=20, y=170+x)
            valor = int(float(datas[i][3])*100)
            y=170+x
            Label(self,text=valor,font=("Courier", 12),fg="white", bg="#0080FF").place(x=40, y=y)
            Label(self,text="%",font=("Courier", 12),fg="white", bg="#0080FF").place(x=65, y=y)
            x+=20


        y=y+35
        Label(self,text="Tabla de Huffman de probabilidades: ",font=("Courier", 12),fg="white", bg="#0080FF").place(x=10, y=y)
    
        ## Calcular las probabilidades de huffman
            ## Calcular la cantidad de iteraciones
 
        iteracion = tamaño - 2
        flag=True
        count=0
        huffman=[]
        huffman.append(datas)
        while(flag):
            count-=1
            values=0
            for c in range(iteracion):
                
                values=round(float(huffman[c][count][3])+float(huffman[c][count-1][3]),4)
                
                t=tamaño-c-1
                corrimiento=0
                datasNew=[]

                for z in range(t):
                    if float(huffman[c][z][3]) <= values :
                        datasNew.append([tamaño+c,"",'',values,tamaño-2])
                        values=0
                        corrimiento+=1
                    else :
                        datasNew.append(datas[z-corrimiento])

                huffman.append(datasNew)
                time.sleep(2)

            
            for d in range(len(huffman)):
                
                yy=y+25
                a=80
                aa=80+(d*a)

                Label(self,text="C",font=("Courier", 12),fg="white", bg="#0080FF").place(x=aa, y=yy) 
                Label(self,text=d,font=("Courier", 12),fg="white", bg="#0080FF").place(x=aa+10, y=yy) 
                for b in range(len(huffman[d])):
                    if d==0:
                        if b==(len(huffman[d])-1):
                            yyy=yy
                    yy=yy+25
                    Label(self,text=huffman[d][b][3],font=("Courier", 12),fg="white", bg="#0080FF").place(x=aa, y=yy)  
                    time.sleep(1)
                time.sleep(2)
            y=yyy+75  
            flag=False

        
        print(huffman)
        Label(self,text="Tabla de Huffman de asignación bits: ",font=("Courier", 12),fg="white", bg="#0080FF").place(x=10, y=y)


    
        ## Calcular los bits de asignación de huffman
        count=-1
        b0='0'
        b1='1'
        huffman[count][-1][2]=b1
        huffman[count][-2][2]=b0
        
        nivelacionMax = huffman[count][-2][0]
        nivelacionMin = huffman[count][-1][0] 
        
        print(huffman)
        print(nivelacionMax)
        print(nivelacionMin)

#        for d in range(len(huffman)-1):
#
#
#            if
#            huffman[count][-1][2]=b1
#            huffman[count][-2][2]=b0
#            nivelacionMax=
#            nivelacionMin=
#
#            c=(d+1)*-1
#            if huffman[count][c][2]=='':
#            else: 
#
#            if count == -1:
#                huffman[count][-1][2]='0'
#                huffman[count][-2][2]=
#            for b in range(len(huffman[count])):
#                if huffman[count][b][2] == '':
#                    huffman[count][b][2]=b0
#
#                    huffman[count][0][2]='0'
#                    huffman[count][1][2]='1'
#
#                    huffman[count][b][2]='1'
#                    huffman[count][b+1][2]='1'
                #huffman[count][0][2]='0'
            #elif 
#            count-=1


    

    time.sleep(1)