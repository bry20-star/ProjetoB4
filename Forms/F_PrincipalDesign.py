
# Importações 

import tkinter as tk
from typing import TYPE_CHECKING
from Styles.Style import Style
from Styles.Tema import Config
from CustomComps.CustomComps import CustomComps as cc
from Forms.Views.V_Hospedes import V_Hospedes
from Forms.Views.V_Hospedagens import V_Hospedagens
from Forms.Views.V_Quartos import V_Quartos
from Forms.Views.V_Reservas import V_Reservas

if TYPE_CHECKING:

    from F_Principal import F_principal

#--------------------------------- Form -----------------------------------------------------------------------------------/

class Form():

    def InicializarComponentes(self: "F_principal"):
        
        # janela

        self.fp = tk.Tk()

        self.pw_Panel = tk.PanedWindow(self.fp)

        self.frm_BarraLateral = tk.Frame(self.pw_Panel)
        self.frm_BarraSuperio = tk.Frame(self.fp)
        self.frm_Botoes = tk.Frame(self.frm_BarraLateral)
        self.frm_Conteudo = tk.Frame(self.pw_Panel)

        # label

        self.lb_BSTitulo = tk.Label(self.frm_BarraSuperio)
        self.lb_FrameTitulo = tk.Label(self.frm_BarraSuperio)
        self.lb_Menu = tk.Label(self.frm_BarraLateral)
        self.lb_LoginNome = tk.Label(self.frm_BarraSuperio)

        #------------------ Home ---------------------------------------------------/
        
        #Frame - Home
      
        self.frm_Home = tk.Frame(self.frm_Conteudo)
        self.lb_HomeTitulo = tk.Label(self.frm_Home)

        #--------------------------------------------------------------------\

        self.V_Hosp = V_Hospedes(self.frm_Conteudo, self)
        self.V_Hospedagens = V_Hospedagens(self.frm_Conteudo, self)
        self.V_Quarto = V_Quartos(self.frm_Conteudo, self)
        self.V_Reservas = V_Reservas(self.frm_Conteudo, self)
        
        #------------------ Funcionários ---------------------------------------------------/

        # Frame - Funcionarios

        self.frm_Funcionarios = tk.Frame(self.frm_Conteudo)

        #--------------------------------------------------------------------\


        #------------------ Relatório ---------------------------------------------------/

        # Frame - Relatório

        self.frm_Relatorio = tk.Frame(self.frm_Conteudo)
        self.frm_BarraSRelatorio = tk.Frame(self.frm_Relatorio)

        # button

        self.btn_Relatorio = tk.Button(self.frm_BarraSRelatorio)

        # text

        self.txt_Relatorio = tk.Text(self.frm_Relatorio)

        #--------------------------------------------------------------------\


        #------------------ Configurações ---------------------------------------------------/

        # Frame - Config

        self.frm_Config = tk.Frame(self.frm_Conteudo)
        
        #--------------------------------------------------------------------\


    #-------------------- Componentes Janela --------------------------------------------------------------------------------------------------------------------------------/

        #
        # Componentes Multiplos - FrameConteudos
        #

        self.frameConteudos = (
            
            self.frm_Conteudo, 
            self.frm_Home, 
            self.V_Hosp.frm_Hospedes,
            self.V_Hospedagens.frm_Hospedagem,
            self.V_Quarto.frm_Quarto, 
            self.V_Reservas.frm_Reserva,
            self.frm_Funcionarios, 
            self.frm_Relatorio, 
            self.frm_Config
            
        )
        
        for frm in self.frameConteudos:

            Style.Frame.Base(frm)
            frm.pack_propagate(False)
            frm.forget()
            
        self.frm_Home.pack(fill="both", expand=True)

        #
        # frm_barraLateral
        #

        self.frm_BarraLateral.config(width=200)
        self.frm_BarraLateral.pack(side="left", fill="y")
        self.frm_BarraLateral.pack_propagate(False)
        Style.Frame.Bord(self.frm_BarraLateral)

        #
        # frm_barraSuperio
        #

        self.frm_BarraSuperio.config(height=60)
        self.frm_BarraSuperio.pack_propagate(False)
        self.frm_BarraSuperio.pack(side="top", fill="x")
        Style.Frame.Bord(self.frm_BarraSuperio)


        #
        # pw_Panel
        #

        self.pw_Panel.config(orient="horizontal")
        self.pw_Panel.config(showhandle=True, sashrelief="flat", sashpad=-2)
        self.pw_Panel.config(bg=Config.tema.destaque, bd=0)
        self.pw_Panel.pack(fill="both", expand=True)
        self.pw_Panel.add(self.frm_BarraLateral)
        self.pw_Panel.add(self.frm_Conteudo)

        #
        # lb_Menu
        #

        self.lb_Menu.config(text="Menu", font=("arial", 15, "bold"))
        self.lb_Menu.pack(fill="x", padx=(1,1), pady=(1,10))
        Style.Label.Hide(self.lb_Menu)

        #
        # lb_HomeTitulo
        #

        self.lb_HomeTitulo.config(text="Home", font=Config.tema.fonteTitulo)  
        self.lb_HomeTitulo.pack(anchor="nw", pady=20, padx= 20)
        Style.Label.Hide(self.lb_HomeTitulo)

        #
        # lb_BSTitulo
        #

        self.lb_BSTitulo.config(text="Accommodation Hotel", font=Config.tema.fonteTitulo)
        self.lb_BSTitulo.pack(side="left", padx=(10, 0))
        Style.Label.Hide(self.lb_BSTitulo)

        #
        # lb_FrameTitulo
        #
        
        self.lb_FrameTitulo.config(text="", font=Config.tema.fonteTitulo)
        self.lb_FrameTitulo.pack(side="left")
        Style.Label.Hide(self.lb_FrameTitulo)

        #
        # lb_LoginNome 
        #

        self.lb_LoginNome.config(font=Config.tema.fonteTitulo)
        self.lb_LoginNome.pack(side="right", padx=5)
        Style.Label.Hide(self.lb_LoginNome)

        #
        # componentes multiplos - buttonsMenu
        #

        self.ButtonsMenu = (
            
            ("Home", self.frm_Home),
            ("Hóspedes", self.V_Hosp.frm_Hospedes),
            ("Hospedagem", self.V_Hospedagens.frm_Hospedagem),
            ("Quartos", self.V_Quarto.frm_Quarto),
            ("Reservas", self.V_Reservas.frm_Reserva),
            ("Funcionários", self.frm_Funcionarios),
            ("Relatório", self.frm_Relatorio),
            ("Configurações", self.frm_Config),

        )

        for texto, frm in self.ButtonsMenu:

            btn = tk.Button(self.frm_BarraLateral, text=texto, command=lambda f=frm, t=texto: self.MostraFrame_Click(f, t))
            Style.Button.Flat(btn)
            btn.pack(fill="x", padx=10, pady=4, ipady=8)

        #
        # F_principal
        #

        self.fp.title("Accommodation Hotel")
        self.fp.geometry("800x600")
        self.fp.state("zoomed")

    #--------------------------------------------------------------------------------------------------------------------------------\

    #---------------------------------- Componentes Home -------------------------------------------------------------------------------------------------/

    #---------------------------------------------------------------------------------------------------------------------------------------\

    #--------------------- Componentes Funcionarios --------------------------------------------------------------------------/

    #-------------------------------------------------------------------------------------------------\

    #----------------------- Componentes Relatorio ---------------------------------------------------------------------/

        #
        # frm_BarraSRelatorio
        # 

        self.frm_BarraSRelatorio.config(height=80)
        self.frm_BarraSRelatorio.pack(side="top", fill="x")
        Style.Frame.Bord(self.frm_BarraSRelatorio)

        #
        # btn_Relatorio
        #

        self.btn_Relatorio.config(text="Fazer Relatorio")
        self.btn_Relatorio.config(command= lambda: self.Click_btn_Relatorio())
        self.btn_Relatorio.pack(side="left", padx=5, pady=5)
        Style.Button.Flat(self.btn_Relatorio)

        #
        # txt_Relatorio
        #

        self.txt_Relatorio.pack(fill="both", expand=True)
        Style.Text.Flat(self.txt_Relatorio)

    #-----------------------------------------------------------------------------------------\

    #-------------------- Componentes Config -----------------------------------------------------------------------/

    #---------------------------------------------------------------------------------------\

#---------------------------------------------------------------------------------------------------------------------------------------------------------\