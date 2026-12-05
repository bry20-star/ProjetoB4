
# importações

from Forms.Views.V_ReservasDesign import View
from Banco.Banco import Banco
from Modelos.Tabelas import Tabelas as tb
import tkinter as tk
from tkinter import messagebox
from typing import TYPE_CHECKING

if TYPE_CHECKING:

    from Forms.F_Principal import F_principal

#------------------------- V_Reservas ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------/

class V_Reservas(View):

    def __init__(self, master: tk.Frame, fp: "F_principal"):
        
        self.fp = fp

        self.InicializarComponentes(master)

        # imcorporando frame list

        self.flt_Reserva.AddColuna("ID", "Quarto", "Entrda", "Saída", "Hóspede")

        reservas = Banco.DQL(f"""
        
            SELECT *
            
            FROM {tb.Reservas.tabela} as tbr

            INNER JOIN {tb.Quartos.tabela} as tbq ON tbr.{tb.Reservas.n_IdQuarto} = tbq.{tb.Quartos.n_Id}

            WHERE tbr.{tb.Reservas.t_Status} = ?

        """,
        
            valores=(
            
                tb.Reservas.ativo["value"]

            )

        )

        for reserva in reservas:

            hosp = Banco.DQL(f""" 
            
                SELECT *

                FROM {tb.HospedesReservas.tabela} as tbhr

                INNER JOIN {tb.Hospedes.tabela} as tbh ON tbh.{tb.Hospedes.n_Id} = tbhr.{tb.HospedesReservas.n_IdHosp}

                WHERE tbhr.{tb.HospedesReservas.n_IdReserva} = {reserva[tb.Reservas.n_Id]}

            """)

            self.flt_Reserva.AddItem(
                
                reserva[ tb.Reservas.n_Id ],
                reserva[ tb.Quartos.t_Nome ],
                reserva[ tb.Reservas.t_DataEntrda ],
                reserva[ tb.Reservas.t_DataSaida ],
                hosp[0][tb.Hospedes.t_Nome] if hosp else "---"

            ).dados = reserva

        # Combo box

        self.cbb_FiltroReserva.ent_Box.config(state="readonly")

        master.after_idle(
        
            lambda: self.cbb_FiltroReserva.AddItem({
        
                "Todos" : "all", 

            })

        )
       

    #--------------------- Metodos --------------------------------------------------------------------------------------------------------------------------/

    def Click_btn_Checkin(self):

        if len(self.flt_Reserva.listSelectLinhas) < 1:

            messagebox.showerror("Error", "Nennhuma reserva selecionada")
            return

        if len(self.flt_Reserva.listSelectLinhas) > 1:

            messagebox.showerror("Error", "Não pode ter mais de uma reservas selecionada")
            return

        linhaAtual = self.flt_Reserva.listSelectLinhas[0]

        Banco.SetDado(
        
            tabela= tb.Reservas.tabela,
            idKey= tb.Reservas.n_Id,
            dadoId= linhaAtual.dados[tb.Reservas.n_Id],

            dados={
            
                tb.Reservas.t_Status : tb.Reservas.inativo["value"]    

            }

        )

        Banco.SetDado(
        
            tabela= tb.Quartos.tabela,
            idKey= tb.Quartos.n_Id,
            dadoId= linhaAtual.dados[tb.Quartos.n_Id],

            dados={
            
                tb.Quartos.t_Status : tb.Quartos.oculpado["value"]

            }

        )

        hospedagensId = Banco.AddDado(
        
            tabela=tb.Hospedagens.tabela,

            dados={
            
                tb.Hospedagens.t_DataEntrada : linhaAtual.dados[tb.Reservas.t_DataEntrda],
                tb.Hospedagens.n_IdQuarto : linhaAtual.dados[tb.Reservas.n_IdQuarto],

            }

        )

        hospsR = Banco.GetDados(
            
            tabela= tb.HospedesReservas.tabela,
            
            params={
            
                tb.HospedesReservas.n_IdReserva : linhaAtual.dados[tb.Reservas.n_Id]

            }

        )

        for hospR in hospsR:

            Banco.AddDado(
            
                tabela= tb.HospedesHospedagens.tabela,

                dados={
                
                    tb.HospedesHospedagens.n_IdHosp : hospR[tb.HospedesReservas.n_IdHosp],
                    tb.HospedesHospedagens.n_IdHospedagem : hospedagensId,
                    tb.HospedesHospedagens.b_Reseponsavel : hospR[tb.HospedesReservas.b_Reseponsavel]

                }

            )

        hospedagem = Banco.GetHospedagens(hospedagensId)[0]

        self.fp.V_Hospedagens.flt_Hospedagem.AddItem(
        
            str(hospedagensId),
            linhaAtual.dados[tb.Quartos.t_Nome],
            hospedagem[tb.Hospedes.t_Nome]

        ).dados = hospedagem

        self.flt_Reserva.RemoveItem(linhaAtual)

    def Click_btn_ReservaEditar(self, form):

        if not self.flt_Reserva.linhaAtual:

            messagebox.showerror("Erro", "Nenhuma Reserva selecionada")
            return

        if len(self.flt_Reserva.listSelectLinhas) > 1:

            messagebox.showerror("Error", "Não pode editar com mais de uma reserva selecionada")
            return

        self.fp.FormAbrir_Click(form, self)

    def SelectItem_cbb_FiltroReserva(self, event):

        status = self.cbb_FiltroReserva.itemAtual.value

        for linha in self.flt_Reserva.listLinhas:

                linha.pack_forget()

        if status == "all":

            for linha in self.flt_Reserva.listLinhas:

                linha.pack(fill="x", expand=True)

            return

        for linha in self.flt_Reserva.listLinhas:

            if linha.dados[ tb.Reservas.t_Status] == status:

                linha.pack(fill="x", expand=True)

    def KeyRelease_ent_BuscarReserva(self):

        buscar = self.ent_BuscarReserva.get().replace(" ","").lower()

        for linha in self.flt_Reserva.listLinhas:

            linha.pack_forget()

        for linha in self.flt_Reserva.listLinhas:

            linha.pack(fill="x", expand=True)

            if not buscar in str(linha.list_cells[4].cget("text")).replace(" ","").lower():

                linha.pack_forget()

        self.flt_Reserva.AtualizarLinhas()

    def Click_btn_ReservaRemover(self):

        # vericações

        if not self.flt_Reserva.linhaAtual:

            messagebox.showerror("Error", "Nenhuma Reserva selecionada")
            return

        if not messagebox.askyesno("Remover?", "Deseja Remover essa Reserva?"): return

        # Remover

        Banco.SetDado(
            
            tabela = tb.Reservas.tabela,
            idKey = tb.Reservas.n_Id,
            dadoId = self.flt_Reserva.linhaAtual.dados[tb.Reservas.n_Id],

            dados = {
            
                tb.Reservas.t_Status : tb.Reservas.inativo["value"]

            }

        )
        
        self.flt_Reserva.RemoveItem(self.flt_Reserva.linhaAtual)

    #------------------------------------------------------------------------------------------------------------------------------\
