
# importações

from typing import TYPE_CHECKING
import tkinter as tk
from tkinter import messagebox
from Forms.F_HospedeEditarDesign import Form
from Banco.Banco import Banco
from Styles.Style import Style
from Modelos.Tabelas import Tabelas as tb

if TYPE_CHECKING:

    from Forms.Views.V_Hospedes import V_Hospedes
#--------------------------------------- F_EditarHospede --------------------------------------------------------------------------------------------------------------------------------------------/

class F_HospedeEditar(Form):

	def __init__(self, master, vp: "V_Hospedes"):

		self.InicializarComponentes(master)

		self.linhaAtual = vp.flt_Hospede.listSelectLinhas[0]
		self.vp = vp

		self.ent_IdHospede.delete(0, tk.END)
		self.ent_IdHospede.insert(0, self.linhaAtual.dados[tb.Hospedes.n_Id])
		self.ent_IdHospede.config(state="readonly")

		self.ent_Hospede.delete(0, tk.END)
		self.ent_Hospede.insert(0, self.linhaAtual.dados[tb.Hospedes.t_Nome])

		self.F_EditarHosp.wait_window()

	#------------------------------------ metodos ------------------------------------------------------------------------------------------------/

	def Click_btn_Confirmar(self):

		# Campo Nome

		ent = self.ent_Hospede

		if not	ent.get().strip(): 
			
			messagebox.showerror("Error",f"Campo {self.lb_Hospede.cget('text')} não pode estar vazio")
			if ent.winfo_exists(): ent.focus_set()
			return

		if not ent.get().replace(" ", "").isalpha(): 
			
			messagebox.showerror("Error", f"Campo {self.lb_Hospede.cget('text')} não pode ter números ou caracters especiais")
			if ent.winfo_exists(): ent.focus_set()
			return

		if "  " in ent.get().strip():

			messagebox.showerror("Error", f"Campo {self.lb_Hospede.cget('text')} não pode ter espaços duplos")
			if ent.winfo_exists(): ent.focus_set()
			return

		if len(ent.get().strip()) > 200:

			messagebox.showerror("Error", f"Nome muito grande")
			if ent.winfo_exists(): ent.focus_set()
			return

		for item in self.vp.flt_Hospede.listLinhas:

			if ent.get().replace(" ","").lower() == str(item.dados[tb.Hospedes.t_Nome]).replace(" ","").lower() and int(self.linhaAtual.dados[tb.Hospedes.n_Id]) != int(item.dados[tb.Hospedes.n_Id]):
	
				messagebox.showerror("Error", f"Hóspede já registrado com esse nome")
				if ent.winfo_exists(): ent.focus_set()
				return

		hospedes = Banco.GetDados(
		
			tabela= tb.Hospedes.tabela,

			params={
				
				tb.Hospedes.b_Ativo : False
				
			}

		)

		if hospedes:

			for hosp in hospedes:

				if str(hosp[tb.Hospedes.t_Nome]).replace(" ", "").lower() != ent.get().replace(" ", "").lower(): continue

				if messagebox.askyesno("Error", "Tem um hóspede inativo com esse nome deseja reativalor?"):

					Banco.SetDado(
				
						tabela= tb.Hospedes.tabela,
						idKey= tb.Hospedes.n_Id,
						dadoId= hosp[tb.Hospedes.n_Id],

						dados={
							
							tb.Hospedes.b_Ativo : True

						}

					)

					self.vp.flt_Hospede.AddItem(hosp[tb.Hospedes.n_Id], hosp[tb.Hospedes.t_Nome]).dados = hosp

				return

		Banco.SetDado(

			dadoId=int(self.ent_IdHospede.get()),
			tabela=tb.Hospedes.tabela,
			idKey=tb.Hospedes.n_Id,

			dados={

				tb.Hospedes.t_Nome : self.ent_Hospede.get().strip()
			}
		)
		
		Hospedes = Banco.GetDados(
			
			tabela= tb.Hospedes.tabela,
			idKey= tb.Hospedes.n_Id,
			dadoÌd= self.linhaAtual.dados[tb.Hospedes.n_Id]

		)

		self.linhaAtual.dados = Hospedes[0]

		self.linhaAtual.list_cells[1].config(text=self.ent_Hospede.get().strip())
		

		self.F_EditarHosp.destroy()

	#-----------------------------------------------------------------------------------------------------------------------------------------------------------\

#---------------------------------------------------------------------------------------------------------------------------------------------------------------------------\