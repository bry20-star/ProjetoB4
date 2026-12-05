
# importações

import tkinter as tk
from Forms.Views.V_HospedagensDesign import View
from tkinter import messagebox
from Banco.Banco import Banco
from Modelos.Tabelas import Tabelas as tb
from typing import TYPE_CHECKING
import datetime
from datetime import date


if TYPE_CHECKING:

    from Forms.F_Principal import F_principal

#------------------------------- V_Hospedagens ----------------------------------------------------------------------------------------------------------/

class V_Hospedagens(View):

    def __init__(self, master, fp: "F_principal"):

        self.fp = fp

        self.InicializarComponentes(master)

        self.flt_Hospedagem.AddColuna(
    
            "ID",
            "Quarto",
            "Hóspede"

        )

        hospedagens = Banco.GetHospedagens()

        if hospedagens:

            for hospedagem in hospedagens:

                if hospedagem[tb.Hospedagens.t_Status] == tb.Hospedagens.inativo["value"]: continue

                self.flt_Hospedagem.AddItem(
                    
                    hospedagem[tb.Hospedagens.n_Id],
                    hospedagem[tb.Quartos.t_Nome],
                    hospedagem[tb.Hospedes.t_Nome]

                ).dados = hospedagem

        self.flt_Hospedagem.SetColuna(peso=2, colunaId=2)

    #------------------------------- Metodos -----------------------------------------------------------------------------------------------------------------/

    def Click_btn_Checkout(self):

        if len(self.flt_Hospedagem.listSelectLinhas) < 1: 

            messagebox.showerror("Error", "Nenhuma Hospedagem selecionada")
            return

        if len(self.flt_Hospedagem.listSelectLinhas) > 1:

            messagebox.showerror("Error", "Não pode fazer Checout com mais de uma hospedagem selecionada")
            return

        linhaAtual = self.flt_Hospedagem.listSelectLinhas[0]

        if not messagebox.askyesno("Checkout", "Deseja fazer checkout?"): return

        Banco.SetDado(
        
            tabela= tb.Hospedagens.tabela,
            idKey= tb.Hospedagens.n_Id,
            dadoId= linhaAtual.dados[tb.Hospedagens.n_Id],

            dados={
                
                tb.Hospedagens.t_Status : tb.Hospedagens.inativo["value"],
                tb.Hospedagens.t_DataSaida : date.today().strftime("%d/%m/%Y")

            }

        )

        self.flt_Hospedagem.RemoveItem(linhaAtual)

    def KeyRelease_ent_BuscarHospedagem(self):

        buscar = self.ent_BuscarHospedagem.get().replace(" ", "").lower()
        
        for linha in self.flt_Hospedagem.listLinhas:

            linha.pack_forget()

        for linha in self.flt_Hospedagem.listLinhas:

            if not buscar in str(linha.dados[tb.Hospedes.t_Nome]).replace(" ", "").lower(): continue

            linha.pack(side="top", fill="x")

        self.flt_Hospedagem.AtualizarLinhas()

    def Click_btn_EditarHospedagem(self):

        if len(self.flt_Hospedagem.listSelectLinhas) < 1:

            messagebox.showerror("Error", "Nenhuma hospedagem selecionada")
            return

        if len(self.flt_Hospedagem.listSelectLinhas) > 1:

            messagebox.showerror("Error", "Não é possivel editar com mais de uma hospedagem selecionda")
            return
            
        from Forms.F_EditarHospedagem import F_EditarHospedagem

        self.fp.FormAbrir_Click(F_EditarHospedagem, self)

    def Click_btn_RemoverHospedagem(self):

        if len(self.flt_Hospedagem.listSelectLinhas) < 1: 

            messagebox.showerror("Error", "Nenhuma hospedagem selecionada")
            return

        if not messagebox.askyesno("Remover", "Deseja remover essas hospedagens"): return

        for linha in list(self.flt_Hospedagem.listSelectLinhas):

            Banco.SetDado(
                
                tabela= tb.Hospedagens.tabela,
                idKey= tb.Hospedagens.n_Id,
                dadoId= linha.dados[tb.Hospedagens.n_Id],

                dados={
                    
                    tb.Hospedagens.t_Status : tb.Hospedagens.inativo["value"]
                    
                }

            )

            Banco.SetDado(
                
                tabela= tb.Quartos.tabela,
                idKey= tb.Quartos.n_Id,
                dadoId= linha.dados[tb.Hospedagens.n_IdQuarto],

                dados={
                    
                    tb.Quartos.t_Status : tb.Quartos.disponivel["value"]
                    
                }

            )

            self.flt_Hospedagem.RemoveItem(linha)

    #---------------------------------------------------------------------------------------------------\

#----------------------------------------------------------------------------------------------------\