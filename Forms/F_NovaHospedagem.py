
# importações

from Forms.F_NovaHospedagemDesign import Form
from Banco.Banco import Banco
from Modelos.Tabelas import Tabelas as tb
from CustomComps.CustomComps import CustomComps as cc
from Styles.Style import Style
import tkinter as tk
from tkinter import messagebox
import datetime 
from datetime import date
from typing import TYPE_CHECKING

if TYPE_CHECKING: 

    from Forms.F_Principal import F_principal

#---------------------------- F_NovaHospedagem ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------/

class F_NovaHospedagem(Form):

    def __init__(self, master, fp: "F_principal"):

        self.InicializarComponentes(master)

        self.fp = fp
        self.list_cbb_Hosp: list[cc.ComboBox] = []

        #-------------- imcorporando cbb Quartos --------------------------------------------------------------------------------/

        quartos = Banco.DQL(f"""
        
            SELECT *
        
            FROM {tb.Quarto.tabela}

            WHERE {tb.Quarto.t_Status} == '{tb.Quarto.disponivel["value"]}' 

        """)

        if quartos:

            for quarto in quartos:

                self.cbb_Quarto.AddItem({ quarto[tb.Quarto.t_Nome] : quarto[tb.Quarto.n_Id] })

        #-------------------------------------------------------------------------------------------------\

        #------------ Imporcorando cbb Hosp ----------------------------------------------------------------------------------------------------------/

        hosps = Banco.DQL(f"""
        
            SELECT *

            FROM {tb.Hospede.tabela}

            WHERE {tb.Hospede.t_Status} != '{tb.Hospede.inativo["value"]}'

        """)

        if hosps:

            for hosp in hosps:

                self.cbb_HospResponsavel.AddItem({ hosp[tb.Hospede.t_Nome] : hosp[tb.Hospede.n_Id] })

        self.list_cbb_Hosp.append(self.cbb_HospResponsavel)

        #--------------------------------------------------------------------------------------------------\

        #-------------------------- Associandos metodos ------------------------------------------------------------------/

        self.btn_AddHosp.config(command= lambda: self.Click_btn_AddHosp())
        self.btn_Confirmar.config(command= lambda: self.Click_btn_Confirmar())

        #--------------------------------------------------------------------------------\

        self.F_Hospedagem.wait_window()

    #------------------------------ Metodos -------------------------------------------------------------------------------------------------------------------------------------------------------------/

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

            FROM {tb.Quarto.tabela}

            WHERE {tb.Quarto.n_Id} = {self.cbb_Quarto.itemAtual.value}

        """)

        if len(self.list_cbb_Hosp) + 1 > quarto[0][tb.Quarto.n_Cap]: 
            
            self.btn_AddHosp.pack_forget()
            return

        self.frm_CardHosp = tk.Frame(self.frm_Hosps)
        self.frm_CardHosp.pack(anchor="w", padx=5, pady=(0, 5))
        Style.Frame.Base(self.frm_CardHosp)

        self.cbb_Hosp = cc.ComboBox(self.frm_CardHosp)
        self.cbb_Hosp.pack(side="left")

        # imcorporando ccb

        hosps = Banco.DQL(f"""
        
            SELECT *
                    
            FROM {tb.Hospede.tabela}

            WHERE {tb.Hospede.t_Status} != '{tb.Hospede.inativo["value"]}'

        """)

        for dado in hosps:

            self.cbb_Hosp.AddItem({ dado[ tb.Hospede.t_Nome ] : dado[ tb.Hospede.n_Id ] })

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

        if not self.Verif_cbb_Quarto(): return

        if not self.Verif_cbb_HospResponsavel(): return

        if not self.Verif_cbb_Hosp(): return

        hospedagemId = Banco.AddDado(
            
            tabela= tb.Hospedagens.tabela,

            dados={
                
                tb.Hospedagens.n_IdQuarto : self.cbb_Quarto.itemAtual.value,
                tb.Hospedagens.t_DataEntrada : date.today().strftime("%d/%m/%Y")
            }
            
        )

        if self.list_cbb_Hosp != []:

            for cbb in self.list_cbb_Hosp:

                responsavel = False

                if cbb == self.cbb_HospResponsavel:

                    responsavel = True

                Banco.AddDado(
                            
                    tabela= tb.HospedesHospedagens.tabela,
                    
                   dados={ 
                    
                       tb.HospedesHospedagens.n_IdHospedagem : hospedagemId,
                       tb.HospedesHospedagens.n_IdHosp : cbb.itemAtual.value,
                       tb.HospedesHospedagens.b_Reseponsavel : responsavel

                   }
                    
                )

        Banco.SetDado(
            
            tabela= tb.Quarto.tabela,
            idKey= tb.Quarto.n_Id,
            dadoId= self.cbb_Quarto.itemAtual.value,

            dados={
                
                tb.Quarto.t_Status : tb.Quarto.oculpado["value"]
                
            }
            
        )

        self.fp.flt_Hospedagem.AddItem( 
            
            hospedagemId,
            self.cbb_Quarto.itemAtual.viewValue,
            self.cbb_HospResponsavel.itemAtual.viewValue
            
        )

        self.F_Hospedagem.destroy()

    def Verif_cbb_Quarto(self):

        cbb = self.cbb_Quarto
        passou = True

        while True:

            if not cbb.ent_Box.get().strip():

                messagebox.showerror("Error", f"Campo {self.lb_Quarto.cget('text')} não pode está vazio")
                passou = False
                break

            achou = False

            for item in cbb.list_Items:

                if cbb.ent_Box.get().replace(" ","").lower() == item.viewValue.replace(" ","").lower():
               
                    achou = True
                    break

            if not achou:

                messagebox.showerror("Error", "Quarto não encontrado")
                passou = False
                break

            quarto = Banco.GetDado(
                
                tabela= tb.Quarto.tabela,
                idKey= tb.Quarto.n_Id,
                dadoÌd= cbb.itemAtual.value
                    
            )

            if quarto:

                if quarto[0][tb.Quarto.n_Cap] < len(self.list_cbb_Hosp):

                    messagebox.showerror("Error", "Hóspedes além da capacidade do quarto")
                    passou = False
                    break

            break

        if not passou:

            if cbb.winfo_exists(): cbb.ent_Box.focus_set()

        return passou

    def Verif_cbb_HospResponsavel(self):

        cbb = self.cbb_HospResponsavel
        passou = True

        while True:

            if not cbb.ent_Box.get().strip():

                messagebox.showerror("Error", f"Campo {self.lb_HospResponsavel.cget('text')} não pode está vazio")
                passou = False
                break

            achou = False

            for item in cbb.list_Items:

                if cbb.ent_Box.get().replace(" ","").lower() == item.viewValue.replace(" ","").lower():
               
                    achou = True
                    break

            if not achou:

                messagebox.showerror("Error", "Hóspede não encontrado")
                passou = False
                break

            break

        if not passou:

            if cbb.winfo_exists(): cbb.ent_Box.focus_set()

        return passou

    def Verif_cbb_Hosp(self):

        cbb = self.cbb_Hosp
        passou = True

        while True:

            for cbb_Hosp in self.list_cbb_Hosp:

                if not cbb_Hosp.ent_Box.get().strip():

                    messagebox.showerror("Error", f"Campo {self.lb_Hosps.cget('text')} não pode ter campos vazios")
                    passou = False
                    break

            if not passou: break

            for cbb_Hosp in self.list_cbb_Hosp:

                for cbb_Hosp2 in self.list_cbb_Hosp:

                    if cbb_Hosp == cbb_Hosp2: continue

                    if cbb_Hosp2.itemAtual.value == cbb_Hosp.itemAtual.value:

                        messagebox.showerror("Error", "Não pode ter hóspedes iguais")
                        passou = False
                        break

                if not passou: break

            if not passou: break

            break

        if not passou:

            if cbb.winfo_exists(): cbb.ent_Box.focus_set()

        return passou

    #--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------\

#-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------\