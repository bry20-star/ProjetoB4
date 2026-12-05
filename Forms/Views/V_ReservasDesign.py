
# importações

import tkinter as tk
from Styles.Style import Style
from CustomComps.CustomComps import CustomComps as cc
from Styles.Tema import Config
from Forms.F_EditarReserva import F_EditarReserva
from Forms.F_NovaReserva import F_NovaReserva
from typing import TYPE_CHECKING

if TYPE_CHECKING:

    from Forms.Views.V_Reservas import V_Reservas

#----------------------- View --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------/

class View():
    
    def InicializarComponentes(self: "V_Reservas", master):

        #------------------ Reservas ---------------------------------------------------/

        # Frame - Reservas

        self.frm_Reserva = tk.Frame(master)
        self.frm_ReservaBotoes = tk.Frame(self.frm_Reserva)
        self.frm_BuscarReserva = tk.Frame(self.frm_Reserva)

        # Label - Quarto

        self.lb_BuscarReservar = tk.Label(self.frm_BuscarReserva)

        # Button - Quarto

        self.btn_ReservaNovo = tk.Button(self.frm_ReservaBotoes)
        self.btn_ReservaEditar = tk.Button(self.frm_ReservaBotoes)
        self.btn_ReservaRenomear = tk.Button(self.frm_ReservaBotoes) 
        self.btn_Checkin = tk.Button(self.frm_ReservaBotoes)

        # Entry - Quarto

        self.ent_BuscarReserva = tk.Entry(self.frm_BuscarReserva)

        # ComboBox - Quarto

        self.cbb_FiltroReserva = cc.ComboBox(self.frm_BuscarReserva)

        # Frame list - Quarto

        self.flt_Reserva = cc.FrameList(self.frm_Reserva)

        #--------------------------------------------------------------------\

        #--------------------------------- Componentes Reservas -------------------------------------------------------------------------------/

        #
        # frm_ReservaBotoes
        #

        self.frm_ReservaBotoes.config(height=60)
        self.frm_ReservaBotoes.pack_propagate(False)
        self.frm_ReservaBotoes.pack(side="bottom", fill="x")
        Style.Frame.Bord(self.frm_ReservaBotoes)

        #
        # frm_BuscarReserva
        #

        self.frm_BuscarReserva.config(height=60)
        self.frm_BuscarReserva.pack_propagate(False)
        self.frm_BuscarReserva.pack(side="top", fill="x")
        Style.Frame.Bord(self.frm_BuscarReserva)

        #
        # lb_BuscaReserva
        #

        self.lb_BuscarReservar.config(text="Pesquisa", font=Config.tema.fonte)
        self.lb_BuscarReservar.pack(side="left", padx=10)
        Style.Label.Hide(self.lb_BuscarReservar)

        #
        # ent_BuscarReserva
        #

        self.ent_BuscarReserva.pack(side="left", padx=10)
        self.ent_BuscarReserva.bind("<KeyRelease>", lambda event: self.KeyRelease_ent_BuscarReserva())
        self.ent_BuscarReserva.config(width=25)
        self.ent_BuscarReserva_text = "Buscar:"
        self.ent_BuscarReserva.insert(0, self.ent_BuscarReserva_text)
        Style.Entry.Bord(self.ent_BuscarReserva)

        #
        # btn_ReservaEditar
        #

        self.btn_ReservaEditar.config(text="Editar")
        self.btn_ReservaEditar.config(command=lambda: self.Click_btn_ReservaEditar(F_EditarReserva))
        self.btn_ReservaEditar.pack(side="left", padx=10)
        Style.Button.Hide(self.btn_ReservaEditar)

        #
        # btn_ReservaRemover
        #

        self.btn_ReservaRenomear.config(text="Remover")
        self.btn_ReservaRenomear.pack(side="left", padx=10)
        self.btn_ReservaRenomear.config(command= lambda: self.Click_btn_ReservaRemover())
        Style.Button.Hide(self.btn_ReservaRenomear)
       
        #
        # btn_ReservaNovo
        #

        self.btn_ReservaNovo.config(text="Novo")
        self.btn_ReservaNovo.pack(side="left", padx=10)
        self.btn_ReservaNovo.config(command= lambda: self.fp.FormAbrir_Click(F_NovaReserva, self))
        Style.Button.Hide(self.btn_ReservaNovo)

        #
        # btn_Checkin
        # 

        self.btn_Checkin.config(text="Check-in")
        self.btn_Checkin.config(command= lambda: self.Click_btn_Checkin())
        self.btn_Checkin.pack(side="left", padx=10)
        Style.Button.Hide(self.btn_Checkin)

        #
        # flt_Reservas
        #

        self.flt_Reserva.pack(fill="both", expand=True)
        Style.FrameList.Zebrado(self.flt_Reserva)

        #
        # cbb_FiltroReserva
        #

        self.cbb_FiltroReserva.pack(side="right", padx=10)
        self.cbb_FiltroReserva.OnSelectItem = self.SelectItem_cbb_FiltroReserva

    #--------------------------------------------------------------------------------------------------------------\

#----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------\
