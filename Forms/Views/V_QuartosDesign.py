
# importações

import tkinter as tk
from Styles.Style import Style
from CustomComps.CustomComps import CustomComps as cc
from Styles.Tema import Config
from Forms.F_NovoQuarto import F_NovoQuarto
from typing import TYPE_CHECKING

if TYPE_CHECKING:

    from Forms.Views.V_Quartos import V_Quartos

#----------------------- View ---------------------------------------------------------------------------------------------------------------------------------/

class View():
    
    def InicializarComponentes(self: "V_Quartos", master):

        #------------------ Quarto ---------------------------------------------------/

        # Frames - Quarto

        self.frm_Quarto = tk.Frame(master)
        self.frm_QuartoLateral = tk.Frame(self.frm_Quarto)
        self.frm_QuartoBotoes = tk.Frame(self.frm_Quarto)
        self.frm_QuartoBusca = tk.Frame(self.frm_QuartoLateral)
        self.frm_QuartoId = tk.Frame(self.frm_QuartoLateral)
        self.frm_QuartoNome = tk.Frame(self.frm_QuartoLateral)
        self.frm_QuartoStatus = tk.Frame(self.frm_QuartoLateral)
        self.frm_QuartoTipo = tk.Frame(self.frm_QuartoLateral)
        self.frm_QuartoCap = tk.Frame(self.frm_QuartoLateral)

        # Labels - Quarto

        self.lb_QuartoBusca = tk.Label(self.frm_QuartoBusca)
        self.lb_QuartoId = tk.Label(self.frm_QuartoId)
        self.lb_QuartoNome = tk.Label(self.frm_QuartoNome)
        self.lb_QuartoStatus = tk.Label(self.frm_QuartoStatus)
        self.lb_QuartoTipo = tk.Label(self.frm_QuartoTipo)
        self.lb_QuartoCap = tk.Label(self.frm_QuartoCap)

        # Buttons - Quarto

        self.btn_QuartoSalvar = tk.Button(self.frm_QuartoBotoes)
        self.btn_RemoverQuarto = tk.Button(self.frm_QuartoBotoes)
        self.btn_QuartoNovo = tk.Button(self.frm_QuartoBotoes)

        # Entry - Quarto

        self.ent_QuartoBusca = tk.Entry(self.frm_QuartoBusca)
        self.ent_QuartoId = tk.Entry(self.frm_QuartoId)
        self.ent_QuartoNome = tk.Entry(self.frm_QuartoNome)

        # nuemric Up Down

        self.nud_QuartoCap = cc.NumericUpDown(self.frm_QuartoCap)
        
        # Combox - Quarto

        self.cbb_QuartoStatus = cc.ComboBox(self.frm_QuartoStatus)
        self.cbb_QuartoTipo = cc.ComboBox(self.frm_QuartoTipo)
        self.cbb_FiltroQuarto = cc.ComboBox(self.frm_QuartoBusca)

        # Frame list

        self.flt_Quarto = cc.FrameList(self.frm_Quarto)

        #--------------------------------------------------------------------\

    #-------------------- Componentes Quartos ----------------------------------------------------------------------------------------------------------/

        #
        # frm_QuartoBotoes
        #

        self.frm_QuartoBotoes.config(height=60)
        self.frm_QuartoBotoes.pack(side="bottom", fill="x")
        self.frm_QuartoBotoes.pack_propagate(False)
        Style.Frame.Bord(self.frm_QuartoBotoes)

        #
        # frm_QuartoLateral
        #

        self.frm_QuartoLateral.config(width=400)
        self.frm_QuartoLateral.pack(side="right", fill="y")
        self.frm_QuartoLateral.pack_propagate(False)
        Style.Frame.Bord(self.frm_QuartoLateral)

        #
        # frm_QuartoBusca
        #

        self.frm_QuartoBusca.config(height=60)
        self.frm_QuartoBusca.pack(side="top", fill="x", pady=(0, 20))
        self.frm_QuartoBusca.pack_propagate(False)
        Style.Frame.Bord(self.frm_QuartoBusca)

        #
        # frm_QuartoId
        #

        self.frm_QuartoId.config(height=80)
        self.frm_QuartoId.pack(side="top", fill="x", expand=True)
        self.frm_QuartoId.pack_propagate(False)
        Style.Frame.Bord(self.frm_QuartoId)

        #
        # frm_QuartoNome
        #

        self.frm_QuartoNome.config(height=80)
        self.frm_QuartoNome.pack(side="top", fill="x", expand=True)
        self.frm_QuartoNome.pack_propagate(False)
        Style.Frame.Bord(self.frm_QuartoNome)

        #
        # frm_QuartoEstado
        #

        self.frm_QuartoStatus.config(height=80)
        self.frm_QuartoStatus.pack(side="top", fill="x", expand=True)
        self.frm_QuartoStatus.pack_propagate(False)
        Style.Frame.Bord(self.frm_QuartoStatus)

        #
        # frm_QuartoTipo
        #

        self.frm_QuartoTipo.config(height=80)
        self.frm_QuartoTipo.pack(side="top", fill="x", expand=True)
        self.frm_QuartoTipo.pack_propagate(False)
        Style.Frame.Bord(self.frm_QuartoTipo)

        #
        # frm_QuartoCap
        #

        self.frm_QuartoCap.config(height=80)
        self.frm_QuartoCap.pack(side="top", fill="x", expand=True, pady=(0, 20))
        self.frm_QuartoCap.pack_propagate(False)
        Style.Frame.Bord(self.frm_QuartoCap)

        #
        # lb_QuartoBusca
        #

        self.lb_QuartoBusca.config(text="Pesquisa", font=Config.tema.fonte)
        self.lb_QuartoBusca.pack(side="left", padx=10)
        Style.Label.Hide(self.lb_QuartoBusca)

        #
        # lb_QuartoId
        #

        self.lb_QuartoId.config(text="ID do quarto")
        self.lb_QuartoId.pack(anchor="w", padx=10, pady=(15, 0))
        Style.Label.Hide(self.lb_QuartoId)

        #
        # lb_QuartoNome
        #

        self.lb_QuartoNome.config(text="Quarto")
        self.lb_QuartoNome.pack(anchor="w", padx=10, pady=(15, 0))
        Style.Label.Hide(self.lb_QuartoNome)

        #
        # lb_QuartoStatus
        #

        self.lb_QuartoStatus.config(text="Status")
        self.lb_QuartoStatus.pack(anchor="w", padx=10, pady=(15, 0))
        Style.Label.Hide(self.lb_QuartoStatus)

        #
        # lb_QuartoTipo
        #

        self.lb_QuartoTipo.config(text="Tipo de quarto")
        self.lb_QuartoTipo.pack(anchor="w", padx=10, pady=(15, 0))
        Style.Label.Hide(self.lb_QuartoTipo)

        #
        # lb_QuartoCap
        #

        self.lb_QuartoCap.config(text="Capacidade")
        self.lb_QuartoCap.pack(anchor="w", padx=10, pady=(15, 0))
        Style.Label.Hide(self.lb_QuartoCap)

        #
        # ent_QuartoBusca
        #

        self.ent_QuartoBusca.pack(side="left", padx=10)
        self.ent_QuartoBusca.bind("<KeyRelease>", lambda event: self.KeyRelease_ent_QuartoBusca())
        self.ent_QuartoBusca.config(width=25)
        self.ent_QuartoBusca_text = "Buscar:"
        self.ent_QuartoBusca.insert(0, self.ent_QuartoBusca_text)
        Style.Entry.Bord(self.ent_QuartoBusca)

        #
        # ent_QuartoId 
        #

        self.ent_QuartoId.pack(side="left", padx=10)
        self.ent_QuartoId.insert(0, "Ex: 10")
        self.ent_QuartoId.config(width=25, state="readonly")
        Style.Entry.Bord(self.ent_QuartoId)

        #
        # ent_QuartoNome  
        #

        self.ent_QuartoNome.pack(side="left", padx=10)
        self.ent_QuartoNome.insert(0, "Ex: Quarto01")
        self.ent_QuartoNome.config(width=25)
        Style.Entry.Bord(self.ent_QuartoNome)

        #
        # nud_QuartoCap 
        #

        self.nud_QuartoCap.pack(side="left", padx=10)
        self.nud_QuartoCap.SetValueMin(1)
        self.nud_QuartoCap.SetValueMax(8)
        self.nud_QuartoCap.config(width=25)
        Style.NumericUpDown.Flat(self.nud_QuartoCap)

        #
        # cbb_QuartoEstado
        #

        self.cbb_QuartoStatus.pack(side="left", padx=10)
        self.cbb_QuartoStatus.ent_Box.config(state="readonly")

        #
        # cbb_QuartoTipo
        #
       
        self.cbb_QuartoTipo.pack(side="left", padx=10)
        self.cbb_QuartoTipo.ent_Box.config(state="readonly")

        #
        # cbb_FiltroQuarto
        #

        self.cbb_FiltroQuarto.ent_Box.config(width=16)
        self.cbb_FiltroQuarto.OnSelectItem = self.SelectItem_cbb_FiltroQuarto
        self.cbb_FiltroQuarto.pack(side="left")

        #
        # btn_QuartoSalvar
        #

        self.btn_QuartoSalvar.config(text="Salvar")
        self.btn_QuartoSalvar.pack(side="left", padx=10)
        self.btn_QuartoSalvar.config(command= lambda: self.Click_btn_QuartoSalvar())
        Style.Button.Hide(self.btn_QuartoSalvar)

        #
        # btn_RemoverQuarto
        #

        self.btn_RemoverQuarto.config(text="Remover")
        self.btn_RemoverQuarto.pack(side="left", padx=10)
        self.btn_RemoverQuarto.config(command=lambda: self.Click_btn_RemoverQuarto())
        Style.Button.Hide(self.btn_RemoverQuarto)

        #
        # btn_QuartoNovo
        #

        self.btn_QuartoNovo.config(text="Novo")
        self.btn_QuartoNovo.pack(side="left", padx=10)
        self.btn_QuartoNovo.config(command= lambda: self.fp.FormAbrir_Click(F_NovoQuarto, self))
        Style.Button.Hide(self.btn_QuartoNovo)

        #
        # flt_Quarto
        #

        self.flt_Quarto.config(bg=Config.tema.segundario)
        self.flt_Quarto.config(width=600)
        self.flt_Quarto.pack(fill="both", expand=True)
        self.flt_Quarto.On_SelectItem = self.SelectItem_Quarto
        Style.FrameList.Zebrado(self.flt_Quarto)

    #------------------------------------------------------------------------------------------------\

#--------------------------------------------------------------------------------------------------------------------------\