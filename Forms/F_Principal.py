
# importações 

from Banco.Banco import Banco
from Forms.F_PrincipalDesign import Form
from Forms.F_Login import F_Login
from Modelos.Login import Login
import tkinter as tk
from tkinter import messagebox
from Modelos.Tabelas import Tabelas as tb

#------------------------------------------------------- F_principal -----------------------------------------------------------------------------------------------------------------------------------------------/

class F_principal(Form):

    def __init__(self):
       
        F_Login()

        self.InicializarComponentes()

        if Login.nome:

            self.lb_LoginNome.config(text="Login - " + Login.nome )

        else:

            self.lb_LoginNome.config(text="Login - ---")

        self.fp.mainloop()

    #------------------ Janela -----------------------------------------------------------------------------------------------------------/

    def FormAbrir_Click(self, f, pai = None):

        if pai:

            f(self.fp, pai)
            return

        f(self.fp, self)

    def MostraFrame_Click(self, frame, txt):

        for i in self.frameConteudos:

            i.pack_forget()
        
        frame.pack(fill="both", expand=True)
        self.lb_FrameTitulo.config(text=" - " + txt)
        
    #---------------------------------------------------------------------------------------------\

#-------------------------------------------------------------------------------------------------------------------------------------------------------------------------\