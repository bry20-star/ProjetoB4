
# importações

import tkinter as tk
from tkinter import messagebox
from Forms.F_LoginDesign import Form
from Modelos.Login import Login
from Banco.Banco import Banco
from Modelos.Tabelas import Tabelas as tb

#------------------------------------------------------- F_Login ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------/

class F_Login(Form):

	def __init__(self):

		self.InicializarComponentes()

		self.mostraSenha = False
		self.tentativas = 1

		self.F_Login.mainloop()

	def Click_btn_MostraSenha(self):

		if not self.mostraSenha:

			self.btn_MostraSenha.config(text="๏_๏")
			self.ent_ContaSenha.config(show="")
			self.mostraSenha = True

		else:

			self.btn_MostraSenha.config(text="x_x")
			self.ent_ContaSenha.config(show="*")
			self.mostraSenha = False

	def Click_btn_Login(self):

		if self.tentativas > 3:

			messagebox.showwarning("Login Invalidado", "Muitas tentativas")
			self.F_Login.destroy()
			return

		if not self.ent_Conta.get().strip():

			messagebox.showerror("Error", f"Campo {self.lb_Conta.cget('text')} não pode está vazio")
			self.ent_Conta.focus_set()
			return

		if not self.ent_Conta.get().replace(" ", "").strip().isalpha():

			messagebox.showerror("Error",f"Campo {self.lb_Conta.cget('text')} não pode ter números, caracteres especiais ou espaços")
			self.ent_Conta.focus_set()
			return

		if not self.ent_ContaSenha.get().strip():

			messagebox.showerror("Error", f"Campo {self.lb_ContaSenha.cget('text')} não pode está vazio")
			self.ent_ContaSenha.focus_set()
			return

		if " " in self.ent_ContaSenha.get().strip():

			messagebox.showerror("Error", f"Campo {self.lb_ContaSenha.cget('text')} não pode ter espaços")
			self.ent_ContaSenha.focus_set()
			return

		if not self.ent_ContaSenha.get().strip().isdigit():

			messagebox.showerror("Error", f"Campo {self.lb_ContaSenha.cget('text')} não pode ter letras, caracteres especiais")
			self.ent_ContaSenha.focus_set()
			return

		conta = self.ent_Conta.get().strip()
		senha = self.ent_ContaSenha.get().strip()
		nome = None


		login = Banco.GetDados(
			
			tabela= tb.Usuarios.tabela,
			
			params={
			
				tb.Usuarios.t_Conta : conta,
				tb.Usuarios.t_Senha : senha

			}

		)

		if login: nome = login[0][tb.Usuarios.t_Nome]

		if not login:

			login = Banco.GetDados(
				
				tabela= tb.Funcionarios.tabela,

				params={
					
					tb.Funcionarios.t_Name : conta,
					tb.Funcionarios.t_Senha : senha
				
				}

			)

			if login: nome = login[0][tb.Funcionarios.t_Name]

		if not login:
		
			messagebox.showerror("Error", "Conta não encontrada")
			self.tentativas += 1
			self.ent_Conta.focus_set()
			return

		Login.nome = nome
		Login.conta = conta

		self.F_Login.destroy()

#------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------\