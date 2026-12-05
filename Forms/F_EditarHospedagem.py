
# importações

from Forms.F_EditarHospedagemDesign import Form
from Banco.Banco import Banco
from Modelos.Tabelas import Tabelas as tb
from typing import TYPE_CHECKING
from CustomComps.CustomComps import CustomComps as cc
import tkinter as tk
from Styles.Style import Style

if TYPE_CHECKING: 

    from Forms.Views.V_Hospedagens import V_Hospedagens

#--------------------------------------- F_EditarHospedagem ----------------------------------------------------------------------------------------------------------------/

class F_EditarHospedagem(Form):

    def __init__(self, master, vp: "V_Hospedagens"):

        self.InicializarComponentes(master)

        self.vp = vp
        self.linhaAtual = self.vp.flt_Hospedagem.listSelectLinhas[0]
        self.list_cbb_Hosp: list[cc.ComboBox] = []

        #------- imcorporando combo box quarto ------------------------------------------------------/

        quartos = Banco.DQL(f"""
        
            SELECT {tb.Quartos.t_Nome}, {tb.Quartos.n_Id}    

            FROM {tb.Quartos.tabela}

            WHERE {tb.Quartos.b_Ativo} AND {tb.Quartos.t_Status} = ? OR {tb.Quartos.n_Id} = ?

        """,
        
            valores=(
                
                tb.Quartos.disponivel["value"],
                self.linhaAtual.dados[tb.Hospedagens.n_IdQuarto]

            )

        )

        if quartos:

            for quarto in quartos:

                self.cbb_Quarto.AddItem({ quarto[tb.Quartos.t_Nome] : quarto[tb.Quartos.n_Id] })

            self.cbb_Quarto.SetItem(self.linhaAtual.dados[tb.Hospedagens.n_IdQuarto])

        #------------------------------------------------------------------\

        #------- imcorporando combo box Hosp ------------------------------------------------------/

        hosps = Banco.DQL(f"""
        
            SELECT {tb.Hospedes.t_Nome}, {tb.Hospedes.n_Id}

            FROM {tb.Hospedes.tabela}

            WHERE {tb.Hospedes.b_Ativo}

        """)

        if hosps:

            for hosp in hosps:

                self.cbb_HospResponsavel.AddItem({ hosp[tb.Hospedes.t_Nome] : hosp[tb.Hospedes.n_Id] })

        self.list_cbb_Hosp.append(self.cbb_HospResponsavel)

        hospedesH = Banco.GetDados(
            
            tabela= tb.HospedesHospedagens.tabela,
            idKey= tb.HospedesHospedagens.n_IdHospedagem,
            dadoÌd= self.linhaAtual.dados[tb.Hospedagens.n_Id]
            
        )

        if hospedesH:

            for hospH in hospedesH:

                if hospH[tb.HospedesHospedagens.b_Reseponsavel]:

                    self.cbb_HospResponsavel.SetItem(hospH[tb.HospedesHospedagens.n_IdHosp])
                    continue

                self.Click_btn_AddHosp()

                self.cbb_Hosp.SetItem(hospH[tb.HospedesHospedagens.n_IdHosp])

        #-------------------------------------------------------------------\

        self.F_Hospedagem.wait_window()

    #--------------------------------- metodos ---------------------------------------------------------------------------------------/
    
    def Click_btn_RemoverHosp(self, frm: tk.Frame, cbb):

        if cbb in self.list_cbb_Hosp:

            self.list_cbb_Hosp.remove(cbb)

        frm.destroy()
        
        if not self.btn_AddHosp.winfo_manager():

            self.btn_AddHosp.pack(side="bottom", fill="x")

        self.altura -= 25

        x = (self.F_Hospedagem.winfo_screenwidth() - self.lagura)//2
        y = (self.F_Hospedagem.winfo_screenheight() - self.altura)//2

        self.F_Hospedagem.geometry(f"{self.lagura}x{self.altura}+{x}+{y}")

    def Click_btn_AddHosp(self):

        quarto = Banco.DQL(f"""
        
            SELECT *

            FROM {tb.Quartos.tabela}

            WHERE {tb.Quartos.n_Id} = {self.cbb_Quarto.itemAtual.value}

        """)

        if len(self.list_cbb_Hosp) + 1 > quarto[0][tb.Quartos.n_Cap]: 
            
            self.btn_AddHosp.pack_forget()
            return

        self.frm_CardHosp = tk.Frame(self.frm_Hosps)
        self.frm_CardHosp.pack(anchor="w", padx=5, pady=(0, 5))
        Style.Frame.Base(self.frm_CardHosp)

        self.cbb_Hosp = cc.ComboBox(self.frm_CardHosp)
        self.cbb_Hosp.pack(side="left")

        # imcorporando ccb

        hosps = Banco.DQL(f"""
        
            SELECT {tb.Hospedes.t_Nome}, {tb.Hospedes.n_Id}
                    
            FROM {tb.Hospedes.tabela}

            WHERE {tb.Hospedes.b_Ativo} 

        """)

        for dado in hosps:

            self.cbb_Hosp.AddItem({ dado[ tb.Hospedes.t_Nome ] : dado[ tb.Hospedes.n_Id ] })

        self.list_cbb_Hosp.append(self.cbb_Hosp)

        self.frm_CardHospButton = tk.Frame(self.frm_CardHosp, width=30)
        self.frm_CardHospButton.pack(side="right", fill="y", padx=(10, 0))
        self.frm_CardHospButton.pack_propagate(False)
        Style.Frame.Base(self.frm_CardHospButton)

        self.btn_RemoverHosp = tk.Button(
                
            self.frm_CardHospButton,
            text="X",
            command= lambda frm=self.frm_CardHosp, cbb=self.cbb_Hosp: self.Click_btn_RemoverHosp(frm, cbb)

        )

        self.btn_RemoverHosp.pack(fill="x", expand=True)
        Style.Button.Flat(self.btn_RemoverHosp)

        self.altura += 25

        x = (self.F_Hospedagem.winfo_screenwidth() - self.lagura)//2
        y = (self.F_Hospedagem.winfo_screenheight() - self.altura)//2

        self.F_Hospedagem.geometry(f"{self.lagura}x{self.altura}+{x}+{y}")

    def Click_btn_Confirmar(self):

        Banco.SetDado(
            
            tabela= tb.Quartos.tabela,
            idKey= tb.Quartos.n_Id,
            dadoId= self.linhaAtual.dados[tb.Hospedagens.n_IdQuarto],

            dados={
                
               tb.Quartos.t_Status : tb.Quartos.disponivel["value"]
                    
            }

        )

        Banco.SetDado(
            
            tabela= tb.Quartos.tabela,
            idKey= tb.Quartos.n_Id,
            dadoId= self.cbb_Quarto.itemAtual.value,

            dados={
                
                tb.Quartos.t_Status : tb.Quartos.oculpado["value"]
               
            }
            
        )

        Banco.SetDado(
        
            tabela= tb.Hospedagens.tabela,
            idKey= tb.Hospedagens.n_Id,
            dadoId= self.linhaAtual.dados[tb.Hospedagens.n_Id],

            dados={
                
                tb.Hospedagens.n_IdQuarto : self.cbb_Quarto.itemAtual.value
            }

        )

        Banco.DeleteDado(
            
            tabela= tb.HospedesHospedagens.tabela,
            idKey= tb.HospedesHospedagens.n_IdHospedagem,
            dadoId= self.linhaAtual.dados[tb.Hospedagens.n_Id]

        )

        for cbb in self.list_cbb_Hosp:

            responsavel = False

            if cbb == self.cbb_HospResponsavel:

                responsavel = True

            Banco.AddDado(
            
                tabela= tb.HospedesHospedagens.tabela,
                
                dados={
                    
                    tb.HospedesHospedagens.n_IdHospedagem : self.linhaAtual.dados[tb.Hospedagens.n_Id],
                    tb.HospedesHospedagens.n_IdHosp : cbb.itemAtual.value,
                    tb.HospedesHospedagens.b_Reseponsavel : responsavel
                    
                }
                
            )

        hospedagens = Banco.GetHospedagens(self.linhaAtual.dados[tb.Hospedagens.n_Id])

        self.linhaAtual.dados = hospedagens[0]

        self.linhaAtual.list_cells[1].config(text=self.cbb_Quarto.itemAtual.viewValue)
        self.linhaAtual.list_cells[2].config(text=self.cbb_HospResponsavel.itemAtual.viewValue)

        self.F_Hospedagem.destroy()

    #---------------------------------------------------------------------------------------------------\

#--------------------------------------------------------------------------------------------------------------\