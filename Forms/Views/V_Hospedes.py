
# importações

from Forms.F_HospedeObs import F_HospedeObs
from Forms.F_HospedeEditar import F_HospedeEditar
from Forms.Views.V_HospedesDesign import View
from Banco.Banco import Banco
from Modelos.Tabelas import Tabelas as tb
from typing import TYPE_CHECKING
import tkinter as tk
from tkinter import messagebox

if TYPE_CHECKING:

    from Forms.F_Principal import F_principal

#--------------------- V_Hospedes --------------------------------------------------------------------------------------------------------/

class V_Hospedes(View):

    def __init__(self, master: tk.Frame, fp: "F_principal"):

        self.fp = fp

        self.InicializarComponentes(master)

        # Frame Hospedes

        self.flt_Hospede.AddColuna("ID", "Hóspede")

        hospedes = Banco.GetDados(
        
            tabela= tb.Hospedes.tabela,

            params={
            
                tb.Hospedes.b_Ativo : True

            }

        )

        for hosp in hospedes:

               linha = self.flt_Hospede.AddItem(hosp[tb.Hospedes.n_Id], hosp[tb.Hospedes.t_Nome])
               linha.dados = hosp

        self.flt_Hospede.SetColuna(colunaId=0, peso=1)
        self.flt_Hospede.SetColuna(colunaId=1, peso=3)

        self.cbb_FiltroHosp.ent_Box.config(state="readonly")

        master.after_idle(
        
            lambda: self.cbb_FiltroHosp.AddItem({
                
                "Todos" : "ALL"
                
            })

        )

    #--------- Frame Hospede ------------------------------------------------------------------------------------------------------------------------------------------------------/

    def cbb_FiltroHosp_SelectItem(self, event): pass

        # status = self.cbb_FiltroHosp.itemAtual.value
        
        # for item in self.flt_Hospede.listLinhas:

        #     item.pack_forget()

        # for item in self.flt_Hospede.listLinhas:

        #     if item.dados[tb.Hospede.t_Status] == status:

        #         item.pack(fill="x", expand=True)
    
    def btn_ObsHospede_Click(self):

        if len(self.flt_Hospede.listSelectLinhas) < 1: 
            
            messagebox.showerror("Error", "Nenhum Hósepede selecionador")
            return
            
        if len(self.flt_Hospede.listSelectLinhas) > 1:

            messagebox.showerror("Error", "Não pode abrir observações com mais de um hóspede selecionador")
            return
              
        self.fp.FormAbrir_Click(F_HospedeObs, self)

    def btn_EditarHospede_Click(self):

        if len(self.flt_Hospede.listSelectLinhas) < 1: 

            messagebox.showerror("Error", "Nenhum Hósepede selecionador")
            return

        if len(self.flt_Hospede.listSelectLinhas) > 1:

            messagebox.showerror("Error", "Não pode editar com mais de um hóspede selecionador")
            return

        self.fp.FormAbrir_Click(F_HospedeEditar, self)

    def btn_RemoverHospede_Click(self):

        if not self.flt_Hospede.linhaAtual: 
            
            messagebox.showerror("Error","Nenhum Hóspede selecionador")
            return

        if (not messagebox.askyesno("Remover?" ,"Deseja Remover Hóspede?")): return

        for hosp in list(self.flt_Hospede.listSelectLinhas):

            Banco.SetDado(
            
                dadoId = hosp.dados[tb.Hospedes.n_Id],
                tabela = tb.Hospedes.tabela,
                idKey = tb.Hospedes.n_Id,
                
                dados={
                
                    tb.Hospedes.b_Ativo : False

                }

            )

            self.flt_Hospede.RemoveItem(hosp)

        self.flt_Hospede.AtualizarLinhas()

            # self.cbb_FiltroHosp_SelectItem(event=None)

    def btn_BuscarHospede_Click(self):

        buscar = self.ent_BuscarHospede.get().replace(" ","").lower()

        for linha in self.flt_Hospede.listLinhas:

            linha.pack_forget()

        for linha in self.flt_Hospede.listLinhas:

            if not buscar in str(linha.dados[tb.Hospedes.t_Nome]).replace(" ", "").lower(): continue

            linha.pack(side="top", fill="x")

        self.flt_Hospede.AtualizarLinhas()

#------------------------------------------------------------------------------------------------------------\
