
# arquivo de desiner

import tkinter as tk
from typing import TYPE_CHECKING
from Styles.Style import Style
from CustomComps.CustomComps import CustomComps as cc

if TYPE_CHECKING:

    from Forms.F_HospedeEditar import F_HospedeEditar

class Form():

    def InicializarComponentes(self: "F_HospedeEditar", master):

        # janela

        self.F_EditarHosp = tk.Toplevel()

        # frames

        self.frm_Conteudo = tk.Frame(self.F_EditarHosp)
        self.frm_IdHospede = tk.Frame(self.frm_Conteudo)
        self.frm_Hospede = tk.Frame(self.frm_Conteudo)

        # labels

        self.lb_IdHospede = tk.Label(self.frm_IdHospede)
        self.lb_Hospede = tk.Label(self.frm_Hospede)

        # entry

        self.ent_IdHospede = tk.Entry(self.frm_IdHospede)
        self.ent_Hospede = tk.Entry(self.frm_Hospede)

        # button

        self.btn_Confirmar = tk.Button(self.frm_Conteudo)
                
        #
        # frm_Conteudo
        #

        self.frm_Conteudo.pack(fill="both", expand=True)
        Style.Frame.Bord(self.frm_Conteudo) 

        #
        # frm_IdHospede
        #

        self.frm_IdHospede.pack(fill="x", side="top")
        self.frm_IdHospede.config(height=80)
        self.frm_IdHospede.pack_propagate(False)
        Style.Frame.Bord(self.frm_IdHospede)

        #
        # frm_Hospede
        #

        self.frm_Hospede.pack(fill="x", side="top")
        self.frm_Hospede.config(height=80)
        self.frm_Hospede.pack_propagate(False)
        Style.Frame.Bord(self.frm_Hospede)

        #
        # lb_IdHospede
        #

        self.lb_IdHospede.pack(anchor="w")
        self.lb_IdHospede.config(height=2, text="ID do Hóspede")
        Style.Label.Hide(self.lb_IdHospede)

        #
        # lb_NameHospede 
        #

        self.lb_Hospede.pack(anchor="w")
        self.lb_Hospede.config(height=2, text="Nome do Hóspede")
        Style.Label.Hide(self.lb_Hospede)

        #
        # ent_IdHospede
        #

        self.ent_IdHospede.pack(anchor="w")
        Style.Entry.Bord(self.ent_IdHospede) 

        #
        # ent_Hospede
        #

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
        # F_EditarHosp
        #
       
        altura = 250
        lagura = 400
        x = (self.F_EditarHosp.winfo_screenwidth() - lagura)//2
        y = (self.F_EditarHosp.winfo_screenheight() - altura)//2
        self.F_EditarHosp.title("Editar Hóspede")
        self.F_EditarHosp.geometry(f"{lagura}x{altura}+{x}+{y}")
        self.F_EditarHosp.resizable(False, False)
        self.F_EditarHosp.transient(master)
        self.F_EditarHosp.grab_set()