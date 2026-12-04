
# importeções 

import tkinter as tk
from Styles.Style import Style
from CustomComps.CustomComps import CustomComps as cc
from Forms.F_HospedeEditar import F_HospedeEditar
from Forms.F_NovoHospede import F_NovoHospede
from Styles.Tema import Config

#------------------------------------- View ---------------------------------------------/

class View():

    def InicializarComponentes(self, master):

        # Frame - Hospede

        self.frm_Hospedes = tk.Frame(master)
        self.frm_BuscarHospede = tk.Frame(self.frm_Hospedes)
        self.frm_BotoesHospedes = tk.Frame(self.frm_Hospedes)
        
        # ComboBox - Hospede

        self.cbb_FiltroHosp = cc.ComboBox(self.frm_BuscarHospede)

        # Label - Hospede

        self.lb_BuscarHospede = tk.Label(self.frm_BuscarHospede)

        # Entry - Hospede

        self.ent_BuscarHospede = tk.Entry(self.frm_BuscarHospede)

        # Button - Hospede

        self.btn_BuscarHospede = tk.Button(self.frm_BuscarHospede)
        self.btn_EditarHospede = tk.Button(self.frm_BotoesHospedes)
        self.btn_ExcluirHospede = tk.Button(self.frm_BotoesHospedes)
        self.btn_ObsHospede = tk.Button(self.frm_BotoesHospedes)
        self.btn_NovoHospede = tk.Button(self.frm_BotoesHospedes)

        self.ent_BuscarHospede = tk.Entry(self.frm_BuscarHospede)

        # Frame list - Hospede

        self.flt_Hospede = cc.FrameList(self.frm_Hospedes)

    #--------------------------------------------- Componentes Hospedes --------------------------------------------------------------------------------/

        #
        # frm_HospedeBuscar
        #

        self.frm_BuscarHospede.config(height=60)
        self.frm_BuscarHospede.pack_propagate(False)
        self.frm_BuscarHospede.pack(side="top", fill="x")
        Style.Frame.Bord(self.frm_BuscarHospede)

        #
        # frm_HospedesBotoes
        #

        self.frm_BotoesHospedes.config(height=60)
        self.frm_BotoesHospedes.pack_propagate(False)
        self.frm_BotoesHospedes.pack(side="bottom", fill="x")
        Style.Frame.Bord(self.frm_BotoesHospedes)

        #
        # lb_BuscarHospede
        #

        self.lb_BuscarHospede.config(text="Pesquisa", font=Config.tema.fonte)
        self.lb_BuscarHospede.pack(side="left", padx=10)
        Style.Label.Hide(self.lb_BuscarHospede)

        # 
        # ent_BuscarHospede
        #

        self.ent_BuscarHospede.pack(side="left", padx=10)
        self.ent_BuscarHospede.insert(0, "Buscar:")
        Style.Entry.Bord(self.ent_BuscarHospede)

        #
        # btn_BuscarHospede
        #

        self.btn_BuscarHospede.config(text="Buscar")
        self.btn_BuscarHospede.pack(side="left", padx=10)
        self.btn_BuscarHospede.config(command=lambda: self.btn_BuscarHospede_Click())
        Style.Button.Hide(self.btn_BuscarHospede)

        #
        # btn_EditarHospede
        #

        self.btn_EditarHospede.config(text="Editar")
        self.btn_EditarHospede.pack(side="left", padx=10)
        self.btn_EditarHospede.config(command=lambda: self.btn_EditarHospede_Click())
        Style.Button.Hide(self.btn_EditarHospede)

        #
        # btn_RemoverHospede
        #

        self.btn_ExcluirHospede.config(text="Remover")
        self.btn_ExcluirHospede.pack(side="left", padx=10)
        self.btn_ExcluirHospede.config(command=lambda: self.btn_RemoverHospede_Click())
        Style.Button.Hide(self.btn_ExcluirHospede)

        #
        # btn_NovoHospede
        #

        self.btn_NovoHospede.config(text="Novo")
        self.btn_NovoHospede.config(command=lambda: self.fp.FormAbrir_Click(F_NovoHospede, self))
        self.btn_NovoHospede.pack(side="left", padx=10) 
        Style.Button.Hide(self.btn_NovoHospede)

        #
        # btn_ObsHospede
        #
        
        self.btn_ObsHospede.config(text="Observações")
        self.btn_ObsHospede.pack(side="left", padx=10)
        self.btn_ObsHospede.config(command=lambda: self.btn_ObsHospede_Click())
        Style.Button.Hide(self.btn_ObsHospede)

        #
        # flt_Hospede
        #

        self.flt_Hospede.config(width=600)
        self.flt_Hospede.pack(fill="both", expand=True)
        Style.FrameList.Zebrado(self.flt_Hospede)

        # cbb_Filtro

        self.cbb_FiltroHosp.pack(side="right", padx=12)
        self.cbb_FiltroHosp.OnSelectItem = self.cbb_FiltroHosp_SelectItem

    #-----------------------------------------------------------------------------------------------------------------------\