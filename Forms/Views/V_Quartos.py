
# importações

from Forms.Views.V_QuartosDesign import View
from Banco.Banco import Banco
from Modelos.Tabelas import Tabelas as tb
import tkinter as tk
from tkinter import messagebox
from typing import TYPE_CHECKING

if TYPE_CHECKING:

    from Forms.F_Principal import F_principal

#------------------------- V_Quartos ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------/

class V_Quartos(View):

    def __init__(self, master: tk.Frame, fp: "F_principal"):
        
        self.fp = fp
        self.linhaAtual = None

        self.InicializarComponentes(master)
  
        # # Frame Quartos

        self.flt_Quarto.AddColuna("ID","Quarto")

        quartos = Banco.GetQuartos()

        for quarto in quartos:

            linha = self.flt_Quarto.AddItem(quarto[tb.Quartos.n_Id], quarto[tb.Quartos.t_Nome])
            linha.dados = quarto

        self.flt_Quarto.SetColuna(colunaId=0, peso=1)
        self.flt_Quarto.SetColuna(colunaId=1, peso=3)

        # # combobox - imcorporando 

        master.after_idle(

            lambda: self.cbb_QuartoStatus.AddItem({
        
                tb.Quartos.disponivel["view"] : tb.Quartos.disponivel["value"], 
                tb.Quartos.oculpado["view"] : tb.Quartos.oculpado["value"], 
                tb.Quartos.manutencao["view"] : tb.Quartos.manutencao["value"]
            
            })

        )

        master.after_idle(
            
            lambda: self.cbb_QuartoTipo.AddItem({
        
                tb.Quartos.standard["view"] : tb.Quartos.standard["value"], 
                tb.Quartos.luxo["view"] : tb.Quartos.luxo["value"], 
                tb.Quartos.suite["view"] : tb.Quartos.suite["value"]
            
            })

        )

        self.cbb_FiltroQuarto.ent_Box.config(state="readonly")

        master.after_idle(
            
            lambda: self.cbb_FiltroQuarto.AddItem({
            
                "Todos": "All",
                "Populares" : "rank",
                tb.Quartos.disponivel["view"] : tb.Quartos.disponivel["value"], 
                tb.Quartos.oculpado["view"] : tb.Quartos.oculpado["value"], 
                tb.Quartos.manutencao["view"] : tb.Quartos.manutencao["value"]
            
            })

        )

     #-------- Frame Quartos ------------------------------------------------------------------------------------------------------------------/

    def SelectItem_cbb_FiltroQuarto(self, event):

        status = self.cbb_FiltroQuarto.itemAtual.value

        for item in self.flt_Quarto.listLinhas:

            item.pack_forget()

        if status == "All":

            for item in self.flt_Quarto.listLinhas:

                item.pack(fill="x", expand=True)

        elif status == "rank":

            list_Hospedagens = []

            for linha in self.flt_Quarto.listLinhas:

                hospedagens = Banco.DQL(f"""
                
                    SELECT count({tb.Hospedagens.n_Id}) as qtde

                    FROM {tb.Hospedagens.tabela}

                    WHERE {tb.Hospedagens.n_IdQuarto} = {linha.dados[tb.Quartos.n_Id]}


                """)
                
                list_Hospedagens.append({ "qtde" : hospedagens[0]["qtde"], "linha" : linha})

            list_Hospedagens.sort(key= lambda item: item["qtde"], reverse=True)

            for hospedagem in list_Hospedagens:

                hospedagem["linha"].pack(side="top", fill="x")

        else:

            for item in self.flt_Quarto.listLinhas:

                if item.dados[tb.Quartos.t_Status] == status:

                    item.pack(fill="x", expand=True)

        self.flt_Quarto.AtualizarLinhas()

    def SelectItem_Quarto(self, event):

        if len(self.flt_Quarto.listSelectLinhas) < 1: return

        linhaAtual = self.flt_Quarto.listSelectLinhas[0]
        self.linhaAtual = linhaAtual

        self.ent_QuartoId.config(state="normal")
        self.ent_QuartoId.delete(0, tk.END)
        self.ent_QuartoId.insert(0, linhaAtual.dados[tb.Quartos.n_Id])
        self.ent_QuartoId.config(state="readonly")

        self.ent_QuartoNome.delete(0, tk.END)
        self.ent_QuartoNome.insert(0, linhaAtual.dados[tb.Quartos.t_Nome])

        self.cbb_QuartoStatus.SetItem(linhaAtual.dados["status"])
        self.cbb_QuartoTipo.SetItem(linhaAtual.dados["tipo"])

        self.nud_QuartoCap.SetValueMin(1)
        self.nud_QuartoCap.SetValue(linhaAtual.dados[tb.Quartos.n_Cap])  

        hospedagens = Banco.DQL(f"""
                
            SELECT count(tbhh.{tb.HospedesHospedagens.n_IdHosp}) as qtde

            FROM {tb.HospedesHospedagens.tabela} as tbhh

            INNER JOIN {tb.Hospedagens.tabela} as tbhd ON tbhd.{tb.Hospedagens.n_Id} = tbhh.{tb.HospedesHospedagens.n_IdHospedagem}

            WHERE tbhd.{tb.Hospedagens.n_IdQuarto} = {linhaAtual.dados[tb.Quartos.n_Id]} AND {tb.Hospedagens.t_Status} = ?


        """,
        
            valores=(
            
                tb.Hospedagens.ativo["value"]

            )

        )

        reservas = Banco.DQL(f"""
        
            SELECT count(tbhr.{tb.HospedesReservas.n_IdHosp}) as qtde

            FROM {tb.HospedesReservas.tabela} as tbhr

            INNER JOIN {tb.Reservas.tabela} as tbr ON tbr.{tb.Reservas.n_Id} = tbhr.{tb.HospedesReservas.n_IdReserva}

            WHERE tbr.{tb.Reservas.n_IdQuarto} = {linhaAtual.dados[tb.Quartos.n_Id]} AND {tb.Reservas.t_Status} = ?

        """,
        
            valores=(
            
                tb.Reservas.ativo["value"]

            )

        )

        maior = None
      
        if reservas:

            for reserva in reservas:

                if  not maior or reserva["qtde"] > maior:

                    maior = reserva["qtde"]

        if hospedagens:

            for hospedagem in hospedagens:

                if not maior or hospedagem["qtde"] > maior:

                    maior = hospedagem["qtde"]
        
        if maior:

            if maior > linhaAtual.dados[tb.Quartos.n_Cap]: 
            
                messagebox.showerror("Error", "Quarto com hóspedes além da capacidade")

            elif maior >= self.nud_QuartoCap._valueMin and maior <= self.nud_QuartoCap._valueMax:

                self.nud_QuartoCap.SetValueMin(maior)

    def KeyRelease_ent_QuartoBusca(self):

        buscar = self.ent_QuartoBusca.get().replace(" ","").lower()

        for item in self.flt_Quarto.listLinhas:

            item.pack_forget()

        for item in self.flt_Quarto.listLinhas:

            if buscar in str(item.dados[tb.Quartos.t_Nome]).replace(" ","").lower():

                item.pack(fill="x", expand=True)

        self.flt_Quarto.AtualizarLinhas()

    def Click_btn_RemoverQuarto(self):

        if not self.linhaAtual:

            messagebox.showerror("Error", "Nenhum Quarto selecionador")
            return

        if not messagebox.askyesno("Excluir Quarto", "Deseja Remover esses quartos?"): return

        for quarto in list(self.flt_Quarto.listSelectLinhas):

            Banco.SetDado(
                
                tabela = tb.Quartos.tabela,
                idKey = tb.Quartos.n_Id,
                dadoId = quarto.dados[tb.Quartos.n_Id],

                dados = {
                    
                    tb.Quartos.b_Ativo : False
                    
                }

            )

            self.flt_Quarto.RemoveItem(quarto)

        self.linhaAtual = None

        self.ent_QuartoId.config(state="normal")
        self.ent_QuartoId.delete(0,tk.END)
        self.ent_QuartoId.insert(0, "Ex: 10")
        self.ent_QuartoId.config(state="readonly")
        self.ent_QuartoNome.delete(0, tk.END)
        self.ent_QuartoNome.insert(0, "Ex: Quarto01")

        self.nud_QuartoCap.SetValue(self.nud_QuartoCap._valueMin)

    def Click_btn_QuartoSalvar(self):

        if not self.linhaAtual:

            messagebox.showerror("Error", "Nenhum Quarto Selecionador")
            return

        if len(self.flt_Quarto.listSelectLinhas) > 1:

            messagebox.showerror("Error", "não pode salvar com mais de um quarto selecionador")
            return

        # campo nome quarto

        ent = self.ent_QuartoNome

        if not ent.get().strip():

            messagebox.showerror("Error", f"Campo {self.lb_QuartoNome.cget('text')} não pode está vazio")
            ent.focus_set()
            return

        if "  " in ent.get().strip():

            messagebox.showerror("Error", f"Campo {self.lb_QuartoNome.cget('text')} não pode ter espaços duplos")
            ent.focus_set()
            return
        
        for l in ent.get().replace(" ",""):

            if l.isdigit(): continue

            if l.isalpha(): continue

            messagebox.showerror("Error", f"Campo {self.lb_QuartoNome.cget('text')} não pode ter caracteres especiais")
            ent.focus_set()
            return

        for item in self.flt_Quarto.listLinhas:

            if str(item.dados[tb.Quartos.t_Nome]).replace(" ", "").lower() == ent.get().replace(" ", "").lower() and item.dados[tb.Quartos.n_Id] != int(self.ent_QuartoId.get()):

                messagebox.showerror("Error", "Quarto já registrado com esse nome")
                ent.focus_set()
                return

        quartos = Banco.GetDados(
        
            tabela= tb.Quartos.tabela,
            
            params={
            
                tb.Quartos.b_Ativo : False 

            }

        )

        if quartos:

            for quarto in quartos:

                if str(quarto[tb.Quartos.t_Nome]).replace(" ", "").lower() != ent.get().replace(" ", "").lower(): continue

                if not messagebox.askyesno("Error", "tem um quarto inativo com esse nome deseja reativalo?"): return

                Banco.SetDado(
                
                    tabela= tb.Quartos.tabela,    
                    idKey= tb.Quartos.n_Id,
                    dadoId= quarto[tb.Quartos.n_Id],

                    dados={
                        
                        tb.Quartos.b_Ativo : True

                    }

                )

                self.flt_Quarto.AddItem(quarto[tb.Quartos.n_Id], quarto[tb.Quartos.t_Nome]).dados = Banco.GetQuartos(quarto[tb.Quartos.n_Id])[0]

                return

        # campo capacidade

        nud = self.nud_QuartoCap

        if not nud.ent_box.get():

            messagebox.showerror("Error", f"Campo {self.lb_QuartoCap.cget('text')} não pode está vazio")
            nud.focus_set()
            return

        # salvando dados

        Banco.SetDado(
            
            tabela=tb.Quartos.tabela,
            dadoId= self.linhaAtual.dados[tb.Quartos.n_Id],
            idKey=tb.Quartos.n_Id,

            dados={
                
                tb.Quartos.t_Nome:  self.ent_QuartoNome.get().strip(),
                tb.Quartos.t_Status: self.cbb_QuartoStatus.itemAtual.value,
                tb.Quartos.t_Tipo: self.cbb_QuartoTipo.itemAtual.value,
                tb.Quartos.n_Cap: self.nud_QuartoCap._value
            }

        )

        self.linhaAtual.list_cells[1].config(text=self.ent_QuartoNome.get().strip())

        self.linhaAtual.dados = Banco.GetQuartos(self.linhaAtual.dados[tb.Quartos.n_Id])[0]

        messagebox.showinfo("Salvor", "Quarto salvor com sucesso")

    #--------------------------------------------------------------------------------------------------------------------\

#-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------\