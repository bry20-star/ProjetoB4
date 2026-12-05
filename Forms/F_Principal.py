
# importações 

import datetime
from Banco.Banco import Banco
from Forms.F_PrincipalDesign import Form
from Forms.F_Login import F_Login
from Modelos.Login import Login
import tkinter as tk
from tkinter import messagebox
from Modelos.Tabelas import Tabelas as tb

#------------------------------------------------------- F_principal -----------------------------------------------------------------------------------------------------------------------------------------------/

class F_principal(Form):

    def __init__(self):
       
        F_Login()

        self.InicializarComponentes()

        if Login.conta:

            self.lb_LoginNome.config(text="Login - " + Login.nome )

        else:

            self.fp.destroy()

        self.fp.mainloop()

    #------------------ Janela -----------------------------------------------------------------------------------------------------------/

    def FormAbrir_Click(self, f, pai = None):

        f(self.fp, pai)

    def MostraFrame_Click(self, frame, txt):

        for i in self.frameConteudos:

            i.pack_forget()
        
        frame.pack(fill="both", expand=True)
        self.lb_FrameTitulo.config(text=" - " + txt)
        
    #---------------------------------------------------------------------------------------------\

    def Click_btn_Relatorio(self, caminho="relatorio_ocupacao.txt"):

        quartos = Banco.GetQuartos()
        contagem = {}

        for quarto in quartos:

            status = quarto["status"]
            contagem[status] = contagem.get(status, 0) + 1

        linhas = [

            "RELATÓRIO DE OCUPAÇÃO - Accommodation Hotel\n",
            f"Gerado em: {datetime.datetime.now().strftime('%d/%m/%Y %H:%M')}\n\n",
            f"Total de quartos: {len(quartos)}\n"

        ]

        for status, qtd in contagem.items():

            linhas.append(f"{status}: {qtd}\n")

        linhas.append("\nQuartos:\n")

        for quarto in quartos:

            linhas.append(f"- {quarto['t_NameQuarto']} ({quarto['tipo']}): {quarto['status']}\n")

        conteudo = "".join(linhas)

        with open(caminho, "w", encoding="utf-8") as arquivo:

            arquivo.write(conteudo)

        self.txt_Relatorio.delete("1.0", "end")
        self.txt_Relatorio.insert("1.0", conteudo)

        messagebox.showinfo("Relatório", "Relatório feito com sucesso!")

        return caminho

#-------------------------------------------------------------------------------------------------------------------------------------------------------------------------\