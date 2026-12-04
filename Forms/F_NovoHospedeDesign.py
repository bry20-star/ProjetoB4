
# importações

import tkinter as tk
from Styles.Style import Style
from CustomComps.CustomComps import CustomComps as cc

#----------------------------- Form --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------/

class Form:

    def InicializarComponentes(self,master):

        # Janela

        self.F_Hosp = tk.Toplevel()

        # frame

        self.frm_Conteudo = tk.Frame(self.F_Hosp)
        self.frm_Hospede = tk.Frame(self.frm_Conteudo)

        # label

        self.lb_Hospede = tk.Label(self.frm_Hospede)

        # entry

        self.ent_Hospede = tk.Entry(self.frm_Hospede)
        
        # button

        self.btn_Confirmar = tk.Button(self.frm_Conteudo)
                
    #----------------------- Componentes Janela --------------------------------------/

        #
        # frm_Conteudo
        #

        self.frm_Conteudo.pack(fill="both", expand=True)
        Style.Frame.Bord(self.frm_Conteudo) 

        #
        # frm_NameHospede
        #

        self.frm_Hospede.pack(fill="x", side="top")
        self.frm_Hospede.config(height=90)
        self.frm_Hospede.pack_propagate(False)
        Style.Frame.Bord(self.frm_Hospede)
        
        #
        # lb_NameHospede 
        #

        self.lb_Hospede.pack(anchor="w")
        self.lb_Hospede.config(height=2, text="Nome do Hóspede")
        Style.Label.Hide(self.lb_Hospede)
        
        #
        # ent_NameHospede
        #

        self.ent_Hospede_text = "ex: Hóspede Nome"
        self.ent_Hospede.insert(0, self.ent_Hospede_text)
        self.ent_Hospede.pack(anchor="w")
        self.ent_Hospede.config(width=40)
        Style.Entry.Bord(self.ent_Hospede)
        
        #
        # btn_Confirmar
        #

        self.btn_Confirmar.pack(side="bottom", expand=True, fill="both")
        self.btn_Confirmar.config(text="Confirmar")
        self.btn_Confirmar.config(command=lambda: self.Click_btn_Confirmar())
        Style.Button.Hide(self.btn_Confirmar)

        #
        # F_NovoHospede
        #

        altura = 180
        lagura = 400
        x = (self.F_Hosp.winfo_screenwidth() - lagura)//2
        y = (self.F_Hosp.winfo_screenheight() - altura)//2
        self.F_Hosp.title("Novo Hóspede")
        self.F_Hosp.geometry(f"{lagura}x{altura}+{x}+{y}")
        self.F_Hosp.resizable(False, False)
        self.F_Hosp.transient(master)
        self.F_Hosp.grab_set()

    #-------------------------------------------------------------------------\

#-----------------------------------------------------------------------------------------------------------------------------------------------\