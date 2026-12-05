
# importações

import tkinter as tk
from CustomComps.CustomComps import CustomComps as cc
from Styles.Style import Style
from Styles.Tema import Config
from typing import TYPE_CHECKING

if TYPE_CHECKING:

    from Forms.Views.V_Hospedagens import V_Hospedagens

#-------------------------- View ------------------------------------------------------------------------------------------------------------/

class View():

    def InicializarComponentes(self: "V_Hospedagens", master):

        # Frame 

        self.frm_Hospedagem = tk.Frame(master)
        self.frm_BotoesHospedagem = tk.Frame(self.frm_Hospedagem)
        self.frm_BuscarHospedagem = tk.Frame(self.frm_Hospedagem)

        # Label 

        self.lb_BuscarHospedagem = tk.Label(self.frm_BuscarHospedagem)
        
        # Entry 

        self.ent_BuscarHospedagem = tk.Entry(self.frm_BuscarHospedagem)

        # Button 

        self.btn_EditarHospedagem = tk.Button(self.frm_BotoesHospedagem)
        self.btn_RemoverHospedagem = tk.Button(self.frm_BotoesHospedagem)
        self.btn_NovoHospedagem = tk.Button(self.frm_BotoesHospedagem)
        self.btn_Checkout = tk.Button(self.frm_BotoesHospedagem)

        # ComboBox 

        self.cbb_FiltraHospedagem = cc.ComboBox(self.frm_BuscarHospedagem)

        # Frame list 

        self.flt_Hospedagem = cc.FrameList(self.frm_Hospedagem)

    #-------------------- Componentes Hospedagem ----------------------------------------------------------------------------------------------------------/

        #
        # frm_BotoesHospedagem
        #

        self.frm_BotoesHospedagem.config(height=60)
        self.frm_BotoesHospedagem.pack_propagate(False)
        self.frm_BotoesHospedagem.pack(side="bottom", fill="x")
        Style.Frame.Bord(self.frm_BotoesHospedagem)

        #
        # frm_BuscarHospedagem
        #

        self.frm_BuscarHospedagem.config(height=60)
        self.frm_BuscarHospedagem.pack_propagate(False)
        self.frm_BuscarHospedagem.pack(side="top", fill="x")
        Style.Frame.Bord(self.frm_BuscarHospedagem)

        #
        # lb_BuscarHospedagem
        #

        self.lb_BuscarHospedagem.config(text="Pesquisar", font=Config.tema.fonte)
        self.lb_BuscarHospedagem.pack(side="left", padx=10)
        Style.Label.Hide(self.lb_BuscarHospedagem)

        # 
        # ent_BuscarHospedagem
        #

        self.ent_BuscarHospedagem.pack(side="left", padx=10)
        self.ent_BuscarHospedagem.insert(0, "Buscar:")
        self.ent_BuscarHospedagem.bind("<KeyRelease>", lambda event: self.KeyRelease_ent_BuscarHospedagem())
        Style.Entry.Bord(self.ent_BuscarHospedagem)

        #
        # btn_EditarHospedagem
        #

        self.btn_EditarHospedagem.config(text="Editar")
        self.btn_EditarHospedagem.pack(side="left", padx=10)
        self.btn_EditarHospedagem.config(command=lambda: self.Click_btn_EditarHospedagem())
        Style.Button.Hide(self.btn_EditarHospedagem)

        #
        # btn_RemoverHospedagem
        #

        self.btn_RemoverHospedagem.config(text="Remover")
        self.btn_RemoverHospedagem.pack(side="left", padx=10)
        self.btn_RemoverHospedagem.config(command=lambda: self.Click_btn_RemoverHospedagem())
        Style.Button.Hide(self.btn_RemoverHospedagem)

        #
        # btn_NovoHospedagem
        #

        from Forms.F_NovaHospedagem import F_NovaHospedagem
        self.btn_NovoHospedagem.config(text="Novo")
        self.btn_NovoHospedagem.config(command=lambda: self.fp.FormAbrir_Click(F_NovaHospedagem, self))
        self.btn_NovoHospedagem.pack(side="left", padx=10) 
        Style.Button.Hide(self.btn_NovoHospedagem)

        #
        # btn_Checkout
        #

        self.btn_Checkout.config(text="Checkout")
        self.btn_Checkout.config(command= lambda: self.Click_btn_Checkout())
        self.btn_Checkout.pack(side="left", padx=10)
        Style.Button.Hide(self.btn_Checkout)


        # cbb_FiltraHospedagem

        self.cbb_FiltraHospedagem.pack(side="right", padx=12)

        # flt_Hospedagem

        self.flt_Hospedagem.config(bg=Config.tema.segundario)
        self.flt_Hospedagem.config(width=600)
        self.flt_Hospedagem.pack(fill="both", expand=True)
        Style.FrameList.Zebrado(self.flt_Hospedagem)

    #-----------------------------------------------------------------------------------------------------------------------\

#-------------------------------------------------------------------------------------------------\