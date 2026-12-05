
# importações 

from typing import TYPE_CHECKING
from Banco.Banco import Banco
from Forms.F_NovoQuartoDesign import Form
import tkinter as tk
from tkinter import messagebox
from Modelos.Tabelas import Tabelas as tb

if TYPE_CHECKING:

	from Forms.Views.V_Quartos import V_Quartos

#----------------------- F_NovoQuarto ----------------------------------------------------------------------------------------------------------------------------------------------------/

class F_NovoQuarto(Form):

	def __init__(self, master, vp: "V_Quartos"):

		self.InicializarComponentes(master)

		self.vp = vp

		# ComboBoxs - imcorporando

		self.cbb_StatusQuarto.AddItem({
		
			tb.Quartos.disponivel["view"] : tb.Quartos.disponivel["value"],
			tb.Quartos.oculpado["view"] : tb.Quartos.oculpado["value"],
			tb.Quartos.manutencao["view"] : tb.Quartos.manutencao["value"]

		})

		self.cbb_TipoQuarto.AddItem({
			
			tb.Quartos.standard["view"] : tb.Quartos.standard["value"],	
			tb.Quartos.luxo["view"] : tb.Quartos.luxo["value"],	
			tb.Quartos.suite["view"] : tb.Quartos.suite["value"]	
		})

		self.F_NovoQuarto.wait_window()

	#------------------------ Metodos ----------------------------------------------------------------------------------------------------------/

	def Click_btn_Confirmar(self):

		# campo Nome Quarto

		ent = self.ent_NomeQuarto

		if ent.get() == self.ent_NomeQuarto_text:

			messagebox.showerror("Error","Nome do Quarto não foi definido")
			if ent.winfo_exists(): ent.focus_set()
			return

		if not ent.get().strip():

			messagebox.showerror("Error", f"Campo {self.lb_NomeQuarto.cget('text')} não pode está vazio")
			if ent.winfo_exists(): ent.focus_set()
			return

		for l in ent.get().replace(" ",""):
				
			if l.isdigit(): continue

			if l.isalpha(): continue

			messagebox.showerror("Error", f"O nome do quarto não ter caracteres especiais")
			if ent.winfo_exists(): ent.focus_set()
			return

		if "  " in ent.get():
			   
			messagebox.showerror("Error", "O nome do quarto não ter espaços duplos")
			if ent.winfo_exists(): ent.focus_set()
			return

		for linha in self.vp.flt_Quarto.listLinhas:

			if str(linha.dados[tb.Quartos.t_Nome]).replace(" ","").lower() == ent.get().replace(" ","").lower():
				
				messagebox.showerror("Error", "Quarto já registrado com esse nome")
				if ent.winfo_exists(): ent.focus_set()
				return

		quartos = Banco.GetDados(
		
			tabela=tb.Quartos.tabela,
			
			params={
			
				tb.Quartos.b_Ativo :False
				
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

				self.vp.flt_Quarto.AddItem(quarto[tb.Quartos.n_Id], quarto[tb.Quartos.t_Nome]).dados = Banco.GetQuartos(quarto[tb.Quartos.n_Id])[0]

				return

		# campo capacidade

		nud = self.nud_CapQuarto

		if not nud.ent_box.get():
				
			messagebox.showerror("Error", f"Campo {self.lb_CapQuarto.cget('text')} não pode está vazio")
			if nud.winfo_exists(): nud.focus_set()
			return

		# Adicionando dados

		quartoId = Banco.AddDado(
			
			tabela=tb.Quartos.tabela,

			dados={
			
				tb.Quartos.t_Nome: self.ent_NomeQuarto.get().strip(),
				tb.Quartos.t_Status: self.cbb_StatusQuarto.itemAtual.value,
				tb.Quartos.t_Tipo: self.cbb_TipoQuarto.itemAtual.value,
				tb.Quartos.n_Cap: self.nud_CapQuarto._value

			}
		)

		self.vp.flt_Quarto.AddItem(
			
				str(quartoId),
				self.ent_NomeQuarto.get().strip()

		).dados = Banco.GetQuartos(quartoId)[0]

		self.F_NovoQuarto.destroy()

	#-----------------------------------------------------------------------------------------------------------------------------------------------------------------------\

#----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------\

