
# importações

from typing import List
from typing import TYPE_CHECKING    
from Forms.F_NovaReservaDesign import Form
from Banco.Banco import Banco
from Modelos.Tabelas import Tabelas as tb
from tkinter import messagebox
from datetime import datetime
from datetime import date
import tkinter as tk
from CustomComps.CustomComps import CustomComps as cc
from Styles.Style import Style

if TYPE_CHECKING:
    
    from Forms.Views.V_Reservas  import V_Reservas

class F_NovaReserva(Form):

    def __init__(self, master, vp: "V_Reservas"):
       
        self.InicializarComponentes(master)
        
        self.vp = vp
        self.list_Hops: List[cc.ComboBox] = []

        # Imcorporando comboBox
        
        quartos = Banco.DQL(f"""
        
            SELECT {tb.Quartos.t_Nome}, {tb.Quartos.n_Id}
        
            FROM {tb.Quartos.tabela}

            WHERE {tb.Quartos.b_Ativo}       

        """)

        for quarto in quartos:

            self.cbb_NomeQuarto.AddItem({ quarto[tb.Quartos.t_Nome] : quarto[tb.Quartos.n_Id] })

        hosps = Banco.DQL(f"""
        
            SELECT {tb.Hospedes.t_Nome}, {tb.Hospedes.n_Id}

            FROM {tb.Hospedes.tabela}

            WHERE {tb.Hospedes.b_Ativo}

        """)

        for hosp in hosps:

           self.cbb_HospResponsavel.AddItem({ hosp[ tb.Hospedes.t_Nome ] : hosp[ tb.Hospedes.n_Id ] })

        self.list_Hops.append(self.cbb_HospResponsavel)

        self.F_Reserva.wait_window()

    #------------------------------ metodos ------------------------------------------------------------------------------------------------/

    def Click_btn_RemoverHosp(self, frm: tk.Frame, cbb):

        if cbb in self.list_Hops:

            self.list_Hops.remove(cbb)

        frm.destroy()
        
        if not self.btn_AddHosp.winfo_manager():

            self.btn_AddHosp.pack(side="bottom", fill="x")

        self.altura -= 25

        x = (self.F_Reserva.winfo_screenwidth() - self.lagura)//2
        y = (self.F_Reserva.winfo_screenheight() - self.altura)//2

        self.F_Reserva.geometry(f"{self.lagura}x{self.altura}+{x}+{y}")

    def Click_btn_AddHosp(self):

        quarto = Banco.GetDados(
                
                tabela= tb.Quartos.tabela,
                idKey= tb.Quartos.n_Id,
                dadoÌd= self.cbb_NomeQuarto.itemAtual.value

        )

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

        for hosp in hosps:

            self.cbb_Hosp.AddItem({ hosp[ tb.Hospedes.t_Nome ] : hosp[ tb.Hospedes.n_Id ] })

        self.list_Hops.append(self.cbb_Hosp)

        frm_CardHospButton = tk.Frame(self.frm_CardHosp, width=30)
        frm_CardHospButton.pack(side="right", fill="y", padx=(10, 0))
        frm_CardHospButton.pack_propagate(False)
        Style.Frame.Base(frm_CardHospButton)
        
        self.btn_RemoverHosp = tk.Button(
                
            frm_CardHospButton,
            text="X",
            command= lambda frm=self.frm_CardHosp, cbb=self.cbb_Hosp: self.Click_btn_RemoverHosp(frm, cbb)

        )

        self.btn_RemoverHosp.pack(fill="x", expand=True)
        Style.Button.Flat(self.btn_RemoverHosp)

        self.altura += 25

        x = (self.F_Reserva.winfo_screenwidth() - self.lagura)//2
        y = (self.F_Reserva.winfo_screenheight() - self.altura)//2

        self.F_Reserva.geometry(f"{self.lagura}x{self.altura}+{x}+{y}")

        
        if quarto[0][tb.Quartos.n_Cap] <= len(self.list_Hops): 
            
            self.btn_AddHosp.pack_forget()
            return

    def Click_btn_Confirmar(self):

        # Verificações de campos 

        # Nome Quarto 

        cbb = self.cbb_NomeQuarto 

        if not cbb.ent_Box.get().strip():

            messagebox.showerror("Error", f"Campo { self.lb_NomeQuarto.cget('text')} não pode está vazio")
            if cbb.winfo_exists(): cbb.ent_Box.focus_set()
            return
        
        achou = False

        for item in cbb.list_Items:

            if cbb.ent_Box.get().replace(" ","").lower() == item.viewValue.replace(" ", "").lower(): achou = True

        if not achou:

            messagebox.showerror("Error", "Quarto não encontrado")
            if cbb.winfo_exists(): cbb.ent_Box.focus_set()
            return

        quarto = Banco.GetDados(
            
            tabela= tb.Quartos.tabela,
            idKey= tb.Quartos.n_Id,
            dadoÌd= self.cbb_NomeQuarto.itemAtual.value
                
        )

        if len(self.list_Hops) > quarto[0][ tb.Quartos.n_Cap]:

            messagebox.showerror("Error", f"Hóspedes alem da capacidade do quarto")
            if self.cbb_Hosp.winfo_exists(): self.cbb_Hosp.focus_set()
            return

        # datas 

        tbm = self.tbm_Data

        datas = tbm.get().split(" até ")

        try:

            datetime.strptime(datas[0], "%d/%m/%Y")

        except:

            messagebox.showerror("Error", "Data de entrada não existe")
            if tbm.winfo_exists(): tbm.focus_set()
            return

        try:

            datetime.strptime(datas[1], "%d/%m/%Y")

        except:

            messagebox.showerror("Error", "Data de saida não existe")
            if tbm.winfo_exists(): tbm.focus_set()
            return

        dataEntrada = datas[0].split("/")
        dataSaida = datas[1].split("/")

        dataEntrada = date(int(dataEntrada[2]), int(dataEntrada[1]), int(dataEntrada[0])) 
        dataSaida = date(int(dataSaida[2]), int(dataSaida[1]), int(dataSaida[0]))

        if dataEntrada == dataSaida:

            messagebox.showwarning("Error", "a reserva tem que dura pelo menos um dia")
            if tbm.winfo_exists(): tbm.focus_set()
            return

        if dataEntrada > dataSaida:

            messagebox.showerror("Error", "data de entrada não pode ser depois da data de saida")
            if tbm.winfo_exists(): tbm.focus_set()
            return
        
        reservas = Banco.DQL(f"""
        
            SELECT *
            
            FROM {tb.Reservas.tabela} as tbr

            INNER JOIN {tb.Quartos.tabela} as tbq ON tbr.{tb.Reservas.n_IdQuarto} = tbq.{tb.Quartos.n_Id}

            WHERE tbr.{tb.Reservas.n_IdQuarto} = {self.cbb_NomeQuarto.itemAtual.value} AND tbr.{tb.Reservas.t_Status} = ?

        """,
        
            valores=(
            
                tb.Reservas.ativo["value"]

            )

        )

        if reservas:
            
            for reserva in reservas:

                dataEntrada1 = str(reserva[tb.Reservas.t_DataEntrda]).split("/")
                dataSaida1 = str(reserva[tb.Reservas.t_DataSaida]).split("/")

                dataEntrada1 = date(int(dataEntrada1[2]), int(dataEntrada1[1]), int(dataEntrada1[0])) 
                dataSaida1= date(int(dataSaida1[2]), int(dataSaida1[1]), int(dataSaida1[0]))

                if dataEntrada < dataSaida1 and dataSaida > dataEntrada1:

                    messagebox.showerror("Error", f"Quarto já reservado pra essas data: entrada {dataEntrada1} saida {dataSaida1}")
                    if tbm.winfo_exists(): tbm.focus_set()
                    return

        for hosp in self.list_Hops:

            for hosp2 in self.list_Hops:

                if hosp.itemAtual.value == hosp2.itemAtual.value and hosp != hosp2:

                    messagebox.showerror("Error", f"não pode té hóspedes iguais")
                    return

        # hospede

        cbb = self.cbb_HospResponsavel

        if not cbb.ent_Box.get().strip():

            messagebox.showerror("Error", f"Campo { self.lb_HospResponsavel.cget('text')} não pode está vazio")
            if cbb.winfo_exists(): cbb.ent_Box.focus_set()
            return
        
        achou = False

        for item in cbb.list_Items:

            if cbb.ent_Box.get().replace(" ", "").lower() == item.viewValue.replace(" ", "").lower(): achou = True

        if not achou:

            messagebox.showerror("Error", "Hóspede não encontrado")
            if cbb.winfo_exists(): cbb.ent_Box.focus_set()
            return

        hospsReservas = Banco.DQL(f"""
            
            SELECT *

            FROM {tb.HospedesReservas.tabela} as tbhr

            INNER JOIN {tb.Hospedes.tabela} as tbh ON tbh.{tb.Hospedes.n_Id} = tbhr.{tb.HospedesReservas.n_IdHosp}

            INNER JOIN {tb.Reservas.tabela} as tbr ON tbr.{tb.Reservas.n_Id} = tbhr.{tb.HospedesReservas.n_IdReserva}

            WHERE 
            
                tbhr.{tb.HospedesReservas.b_Reseponsavel}
                AND tbhr.{tb.HospedesReservas.n_IdHosp} = {self.cbb_HospResponsavel.itemAtual.value} 
                AND tbr.{tb.Reservas.n_IdQuarto} = {self.cbb_NomeQuarto.itemAtual.value} 

        """)

        if hospsReservas: 

            messagebox.showerror("Error", "Hóspede já possuir reserva nesse quarto")
            if cbb.winfo_exists(): cbb.ent_Box.focus_set()
            return

        # adicionando dados 

        reservaId = Banco.AddDado(
        
            tabela=tb.Reservas.tabela,
            
            dados = {
                
                tb.Reservas.n_IdQuarto: self.cbb_NomeQuarto.itemAtual.value,
                tb.Reservas.t_DataEntrda: datas[0],
                tb.Reservas.t_DataSaida: datas[1],

            }

        )

        for cbb_Hosp in self.list_Hops:

            responsavel = False

            if not cbb_Hosp: continue

            if cbb_Hosp == self.cbb_HospResponsavel:

                responsavel = True
            
            Banco.AddDado(
            
                tabela= tb.HospedesReservas.tabela,    
        
                dados= {
            
                    tb.HospedesReservas.n_IdReserva: reservaId,
                    tb.HospedesReservas.n_IdHosp: cbb_Hosp.itemAtual.value,
                    tb.HospedesReservas.b_Reseponsavel: responsavel

                }

            )   

        reservas = Banco.DQL(f"""
        
            SELECT *
            
            FROM {tb.Reservas.tabela} as tbr

            INNER JOIN {tb.Quartos.tabela} as tbq ON tbr.{tb.Reservas.n_IdQuarto} = tbq.{tb.Quartos.n_Id}
        
            WHERE tbr.{tb.Reservas.n_Id} = {reservaId}

        """)

        self.vp.flt_Reserva.AddItem(
            
            str(reservaId), 
            self.cbb_NomeQuarto.itemAtual.viewValue,
            datas[0],
            datas[1],
            self.cbb_HospResponsavel.itemAtual.viewValue

        ).dados = reservas[0] 

        self.F_Reserva.destroy()

    #-------------------------------------------------------------------------------------------\







