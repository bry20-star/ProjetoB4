
# importações 

from Banco.Banco import Banco
from Forms.F_PrincipalDesign import Form
from Forms.F_EditarHospede import F_EditarHospede
from Forms.F_HospedeObs import F_HospedeObs
from Forms.F_EditarReserva import F_EditarReserva
from Forms.F_Login import F_Login
from Modelos.Login import Login
import tkinter as tk
from tkinter import messagebox
from Modelos.Tabelas import Tabelas as tb

#------------------------------------------------------- F_principal -----------------------------------------------------------------------/

class F_principal(Form):

    def __init__(self):
       
        F_Login()

        self.InicializarComponentes()

        if Login.nome:

            self.lb_LoginNome.config(text="Login - " + Login.nome )

        else:

            self.lb_LoginNome.config(text="Login - ---")

        self.itemAtualQuarto = None

        # Frame Hospedes

        self.flt_Hospede.AddColuna("ID", "Hóspede")

        dados = Banco.DQL(f"""

            SELECT *
                    
            FROM 

                {tb.Hospede.tabela} as 'tbh'
               
            WHERE

                tbh.{ tb.Hospede.t_Status} != '{tb.Hospede.inativo["value"]}'

        """)

        for i, dado in  enumerate(dados):

            self.flt_Hospede.AddItem(dado[tb.Hospede.n_Id], dado[tb.Hospede.t_Nome])
            self.flt_Hospede.listLinhas[i].dados = dado

        self.flt_Hospede.SetColuna(colunaId=0, peso=1)
        self.flt_Hospede.SetColuna(colunaId=1, peso=3)

        self.cbb_FiltroHosp.ent_Box.config(state="readonly")

        # Frame Quartos

        self.flt_Quarto.AddColuna("ID","Quarto")

        dados = Banco.DQL(f"""
            
            SELECT *,

                CASE 

                    WHEN {tb.Quarto.t_Tipo} = '{tb.Quarto.standard["value"]}' THEN '{tb.Quarto.standard["view"]}'
                    WHEN {tb.Quarto.t_Tipo} = '{tb.Quarto.luxo["value"]}' THEN '{tb.Quarto.luxo["view"]}'
                    WHEN {tb.Quarto.t_Tipo} = '{tb.Quarto.suite["value"]}' THEN '{tb.Quarto.suite["view"]}'

                END as 'tipo',

                CASE 

                    WHEN {tb.Quarto.t_Status} = '{tb.Quarto.disponivel["value"]}' THEN '{tb.Quarto.disponivel["view"]}'
                    WHEN {tb.Quarto.t_Status} = '{tb.Quarto.oculpado["value"]}' THEN '{tb.Quarto.oculpado["view"]}'
                    WHEN {tb.Quarto.t_Status} = '{tb.Quarto.manutencao["value"]}' THEN '{tb.Quarto.manutencao["view"]}'

                END as 'estado'

            FROM
                
                {tb.Quarto.tabela} 

            WHERE 

                {tb.Quarto.t_Status} != '{tb.Quarto.inativo["value"]}'
        
        """)

        for i, dado in enumerate(dados):

            self.flt_Quarto.AddItem(dado[tb.Quarto.n_Id], dado[tb.Quarto.t_Nome])
            self.flt_Quarto.listLinhas[i].dados = dado

        self.flt_Quarto.SetColuna(colunaId=0, peso=1)
        self.flt_Quarto.SetColuna(colunaId=1, peso=3)

        # combobox - imcorporando 

        self.cbb_QuartoStatus.AddItem({
        
            tb.Quarto.disponivel["view"] : tb.Quarto.disponivel["value"], 
            tb.Quarto.oculpado["view"] : tb.Quarto.oculpado["value"], 
            tb.Quarto.manutencao["view"] : tb.Quarto.manutencao["value"]
            
        })

        self.cbb_QuartoTipo.AddItem({
        
            tb.Quarto.standard["view"] : tb.Quarto.standard["value"], 
            tb.Quarto.luxo["view"] : tb.Quarto.luxo["value"], 
            tb.Quarto.suite["view"] : tb.Quarto.suite["value"]
            
        })

        self.cbb_FiltroQuarto.ent_Box.config(state="readonly")

        self.cbb_FiltroQuarto.AddItem({
            
            "Todos": "All",
            tb.Quarto.disponivel["view"] : tb.Quarto.disponivel["value"], 
            tb.Quarto.oculpado["view"] : tb.Quarto.oculpado["value"], 
            tb.Quarto.manutencao["view"] : tb.Quarto.manutencao["value"]
            
        })

        #-------------------- frame Reservas ---------------------------------------------/

        # imcorporando frame list

        self.flt_Reserva.AddColuna("ID", "Quarto", "Entrda", "Saída", "Hóspede")

        reservas = Banco.DQL(f"""
        
            SELECT *
            
            FROM

                { tb.Reservas.tabela } as tbr

            INNER JOIN

                { tb.Quarto.tabela } as tbq ON tbr.{ tb.Reservas.n_IdQuarto } = tbq.{ tb.Quarto.n_Id }

            WHERE

                tbr.{tb.Reservas.t_Status } != '{tb.Reservas.inativo["value"]}'

        """)


        for reserva in reservas:

            hosp = Banco.DQL(f""" 
            
                SELECT *

                FROM {tb.HospedesReservas.tabela} as tbhr

                INNER JOIN {tb.Hospede.tabela} as tbh ON tbh.{tb.Hospede.n_Id} = tbhr.{tb.HospedesReservas.n_IdHosp}

                WHERE tbhr.{tb.HospedesReservas.n_IdReserva} = {reserva[tb.Reservas.n_Id]}

            """)

            hospNome = "---"

            if hosp:

                hospNome = hosp[0][tb.Hospede.t_Nome]

            self.flt_Reserva.AddItem(
                
                reserva[ tb.Reservas.n_Id ],
                reserva[ tb.Quarto.t_Nome ],
                reserva[ tb.Reservas.t_DataEntrda ],
                reserva[ tb.Reservas.t_DataSaida ],
                hospNome

            ).dados = reserva

        # Combo box

        self.cbb_FiltroReserva.ent_Box.config(state="readonly")

        self.cbb_FiltroReserva.AddItem({
        
            "Todos" : "all", 

        })

        #---------------------------------------------------------------------\

        #---------------------- Frame Hospedagem ------------------------------------------------------------/
        
        self.flt_Hospedagem.AddColuna(
            
            "ID",
            "Quarto",
            "Hóspede"   

        )

        hospedagens = Banco.DQL(f"""
        
            SELECT *    

            FROM {tb.Hospedagens.tabela} tbhd

            INNER JOIN {tb.Quarto.tabela} as tbq ON tbq.{tb.Quarto.n_Id} = tbhd.{tb.Hospedagens.n_IdQuarto}

        """)

        if hospedagens:

            for hospedagem in hospedagens:

                hosp = Banco.DQL(f"""
                
                    SELECT *

                    FROM {tb.HospedesHospedagens.tabela} as tbhd

                    INNER JOIN {tb.Hospede.tabela} as tbh ON tbh.{tb.Hospede.n_Id} = tbhd.{tb.HospedesHospedagens.n_IdHosp}

                    WHERE tbhd.{tb.HospedesHospedagens.n_IdHospedagem} = {hospedagem[tb.Hospedagens.n_Id]} AND tbhd.{tb.HospedesHospedagens.b_Reseponsavel}

                """)

                self.flt_Hospedagem.AddItem(
                    
                    hospedagem[tb.Hospedagens.n_Id],
                    hospedagem[tb.Quarto.t_Nome],
                    hosp[0][tb.Hospede.t_Nome] 

                ).dados = hospedagem

        self.flt_Hospedagem.SetColuna(peso=2, colunaId=2)

        #-----------------------------------------------------------------------------------------\

        self.fp.mainloop()

    #------------------ Janela ------------------------------------------------------------------/

    def FormAbrir_Click(self, f):

        if f == F_EditarHospede:
            
            if not self.flt_Hospede.linhaAtual: 
                
                messagebox.showerror("Error","Nenhum Hóspede selecionador")
                return 

        f(self.fp, self)

    def MostraFrame_Click(self, frame, txt):

        for i in self.frameConteudos:

            i.pack_forget()
        
        frame.pack(fill="both", expand=True)
        self.lb_FrameTitulo.config(text=" - " + txt)

    #------------------------------------------------------------------------------------------------------------------------------------------\

    #--------- Frame Hospede ------------------------------------------------------------------------------------------------------------------------------------------------------/

    def cbb_FiltroHosp_SelectItem(self, event): pass

        # status = self.cbb_FiltroHosp.itemAtual.value
        
        # for item in self.flt_Hospede.listLinhas:

        #     item.pack_forget()

        # for item in self.flt_Hospede.listLinhas:

        #     if item.dados[tb.Hospede.t_Status] == status:

        #         item.pack(fill="x", expand=True)
                
    def btn_ObsHospede_Click(self):

        if not self.flt_Hospede.linhaAtual: 

            messagebox.showerror("Error", "Nenhum Hósepede selecionador")
            return

        if len(self.flt_Hospede.listSelectLinhas) > 1:

            messagebox.showerror("Error", "Não pode abrir observações com mais de um hóspede selecionador")
            return

        self.FormAbrir_Click(F_HospedeObs)

    def btn_EditarHospede_Click(self):

        if len(self.flt_Hospede.listSelectLinhas) > 1:

            messagebox.showerror("Error", "Não pode editar com mais de um hóspede selecionador")
            return

        self.FormAbrir_Click(F_EditarHospede)

    def btn_RemoverHospede_Click(self):

        if not self.flt_Hospede.linhaAtual: 
            
            messagebox.showerror("Error","Nenhum Hóspede selecionador")
            return

        if (not messagebox.askyesno("Remover?" ,"Deseja Remover Hóspede?")): return

        for hosp in list(self.flt_Hospede.listSelectLinhas):

            Banco.SetDado(
            
                dadoId = hosp.dados[tb.Hospede.n_Id],
                tabela = tb.Hospede.tabela,
                idKey = tb.Hospede.n_Id,
         
                dados = {
                
                    tb.Hospede.t_Status : tb.Hospede.inativo["value"]

                }

            )

            dados = Banco.DQL(f"""

                SELECT *
                    
                    FROM 

                        {tb.Hospede.tabela} as 'tbh'

				    WHERE {tb.Hospede.n_Id} = {hosp.dados[tb.Hospede.n_Id]}
                    
            """)

            hosp.dados = dados[0]

            self.flt_Hospede.RemoveItem(hosp)

        self.flt_Hospede.AtualizarLinhas()

            # self.cbb_FiltroHosp_SelectItem(event=None)
            
    def btn_BuscarHospede_Click(self):

        if self.ent_BuscarHospede.get() == "" or self.ent_BuscarHospede.get() == "Buscar:" : 

            for item in self.flt_Hospede.listLinhas:

                item.pack_forget()

            for item in self.flt_Hospede.listLinhas:

                item.pack(fill="x", expand=True)
            
        else:

            for item in self.flt_Hospede.listLinhas:

                item.pack(fill="x", expand=True)

                if not self.ent_BuscarHospede.get().lower() in str(item.dados[tb.Hospede.t_Nome]).lower():

                    item.pack_forget()

        self.flt_Hospede.AtualizarLinhas()

    #----------------------------------------------------------------------------------------------------------\

    #-------- Frame Quartos ------------------------------------------------------------------------------------------------------------------/

    def cbb_FiltroQuarto_SelectItem(self, event):

        status = self.cbb_FiltroQuarto.itemAtual.value

        for item in self.flt_Quarto.listLinhas:

            item.pack_forget()

        if status == "All":

            for item in self.flt_Quarto.listLinhas:

                item.pack(fill="x", expand=True)

        else:

            for item in self.flt_Quarto.listLinhas:

                if item.dados[tb.Quarto.t_Status] == status:

                    item.pack(fill="x", expand=True)

        self.flt_Quarto.On_AtulizarLinha(self.flt_Quarto)

    def SelectItem_Quarto(self, event):

        if not self.flt_Quarto.linhaAtual: return

        item = self.flt_Quarto.linhaAtual
        self.itemAtualQuarto = item

        self.ent_QuartoId.config(state="normal")
        self.ent_QuartoId.delete(0, tk.END)
        self.ent_QuartoId.insert(0, item.list_cells[0].cget("text"))
        self.ent_QuartoId.config(state="readonly")
        self.ent_QuartoNome.delete(0, tk.END)
        self.ent_QuartoNome.insert(0, self.flt_Quarto.linhaAtual.list_cells[1].cget("text"))

        self.cbb_QuartoStatus.SetItem(item.dados["estado"])
        self.cbb_QuartoTipo.SetItem(item.dados["tipo"])

        quarto = Banco.DQL(f"""
        
            SELECT *

            FROM

                { tb.Quarto.tabela } as tbq

        """)

        # if quarto[0]["qtde"] > item.dados[tb.Quarto.n_Cap]:

        #     messagebox.showerror("Error", f"Esse quarto tem hóspedes além da capacidade - {quarto[0]['qtde']}")
        #     return

        # if  quarto[0]["qtde"] == 0:

        #     self.nud_QuartoCap.SetValueMin(1)

        # else:

        #     self.nud_QuartoCap.SetValueMin(quarto[0]["qtde"])

        self.nud_QuartoCap.SetValue(item.dados[tb.Quarto.n_Cap])

    def KeyRelease_ent_QuartoBusca(self, event):

        buscar = self.ent_QuartoBusca.get().replace(" ","").lower()

        for item in self.flt_Quarto.listLinhas:

            item.pack_forget()

        for item in self.flt_Quarto.listLinhas:

            if buscar in str(item.dados[tb.Quarto.t_Nome]).replace(" ","").lower():

                item.pack(fill="x", expand=True)

        self.flt_Quarto.AtualizarLinhas()

    def Click_btn_RemoverQuarto(self):

        if not self.itemAtualQuarto:

            messagebox.showerror("Error", "Nenhum Quarto selecionador")
            return

        if not messagebox.askyesno("Excluir Quarto", "Deseja Remover esses quartos?"): return

        for quarto in list(self.flt_Quarto.listSelectLinhas):

            Banco.SetDado(
                
                tabela = tb.Quarto.tabela,
                idKey = tb.Quarto.n_Id,
                dadoId = quarto.dados[tb.Quarto.n_Id],

                dados = {
                    
                    tb.Quarto.t_Status : tb.Quarto.inativo["value"]
                    
                }

            )

            self.flt_Quarto.RemoveItem(quarto)

        self.itemAtualQuarto = None

        self.ent_QuartoId.config(state="normal")
        self.ent_QuartoId.delete(0,tk.END)
        self.ent_QuartoId.insert(0, "Ex: 10")
        self.ent_QuartoId.config(state="readonly")
        self.ent_QuartoNome.delete(0, tk.END)
        self.ent_QuartoNome.insert(0, "Ex: Quarto01")

        self.nud_QuartoCap.SetValue(self.nud_QuartoCap._valueMin)

    def Click_btn_QuartoSalvar(self):

        if not self.itemAtualQuarto:

            messagebox.showerror("Error", "Nenhum Quarto Selecionador")
            return

        if len(self.flt_Quarto.listSelectLinhas) > 1:

            messagebox.showerror("Error", "não pode salvar com mais de um quarto selecionador")
            return

        # campo nome quarto

        ent = self.ent_QuartoNome

        if not ent.get().strip():

            messagebox.showerror("Error", f"Campo {self.lb_QuartoNome.cget('text')} não pode esta vazio")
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

            if str(item.dados[tb.Quarto.t_Nome]).replace(" ", "").lower() == ent.get().replace(" ", "").lower() and item.dados[tb.Quarto.n_Id] != int(self.ent_QuartoId.get()):

                messagebox.showerror("Error", "Quarto já registrado com esse nome")
                ent.focus_set()
                return

        # campo capacidade

        nud = self.nud_QuartoCap

        if not nud.ent_box.get():

            messagebox.showerror("Error", f"Campo {self.lb_QuartoCap.cget('text')} não pode está vazio")
            nud.focus_set()
            return

        # salvando dados

        Banco.SetDado(
            
            tabela=tb.Quarto.tabela,
            dadoId= self.itemAtualQuarto.dados[tb.Quarto.n_Id],
            idKey=tb.Quarto.n_Id,

            dados={
                
                tb.Quarto.t_Nome:  self.ent_QuartoNome.get().strip(),
                tb.Quarto.t_Status: self.cbb_QuartoStatus.itemAtual.value,
                tb.Quarto.t_Tipo: self.cbb_QuartoTipo.itemAtual.value,
                tb.Quarto.n_Cap: self.nud_QuartoCap._value
            }

        )

        self.itemAtualQuarto.list_cells[1].config(text=self.ent_QuartoNome.get().strip())

        dados = Banco.DQL(f"""
            
            SELECT *,

                CASE 

                    WHEN {tb.Quarto.t_Tipo} = '{tb.Quarto.standard["value"]}' THEN '{tb.Quarto.standard["view"]}'
                    WHEN {tb.Quarto.t_Tipo} = '{tb.Quarto.luxo["value"]}' THEN '{tb.Quarto.luxo["view"]}'
                    WHEN {tb.Quarto.t_Tipo} = '{tb.Quarto.suite["value"]}' THEN '{tb.Quarto.suite["view"]}'

                END as 'tipo',

                CASE 

                    WHEN {tb.Quarto.t_Status} = '{tb.Quarto.disponivel["value"]}' THEN '{tb.Quarto.disponivel["view"]}'
                    WHEN {tb.Quarto.t_Status} = '{tb.Quarto.oculpado["value"]}' THEN '{tb.Quarto.oculpado["view"]}'
                    WHEN {tb.Quarto.t_Status} = '{tb.Quarto.manutencao["value"]}' THEN '{tb.Quarto.manutencao["view"]}'

                END as 'estado'

            FROM
                
                {tb.Quarto.tabela}
                
                WHERE {tb.Quarto.n_Id} = {self.itemAtualQuarto.dados[tb.Quarto.n_Id]}
                
        """)

        self.itemAtualQuarto.dados = dados[0]

        messagebox.showinfo("Salvor", "Quarto salvor com sucesso")

    #--------------------------------------------------------------------------------------------------------------------\

    #--------------------- frame Reservas --------------------------------------------------------------------------------------------------------------------------/

    def Click_btn_ReservaEditar(self):

        if not self.flt_Reserva.linhaAtual:

            messagebox.showerror("Erro", "Nenhuma Reserva selecionada")
            return

        if len(self.flt_Reserva.listSelectLinhas) > 1:

            messagebox.showerror("Error", "Não pode editar com mais de uma reserva selecionada")
            return

        self.FormAbrir_Click(F_EditarReserva)

    def SelectItem_cbb_FiltroReserva(self, event):

        status = self.cbb_FiltroReserva.itemAtual.value

        for item in self.flt_Reserva.listLinhas:

                item.pack_forget()

        if status == "all":

            for item in self.flt_Reserva.listLinhas:

                item.pack(fill="x", expand=True)

            return

        for item in self.flt_Reserva.listLinhas:

            if item.dados[ tb.Reservas.t_Status] == status:

                item.pack(fill="x", expand=True)

    def KeyRelease_ent_BuscarReserva(self, event):

        buscar = self.ent_BuscarReserva.get().replace(" ","").lower()

        for item in self.flt_Reserva.listLinhas:

            item.pack_forget()

        for item in self.flt_Reserva.listLinhas:

            item.pack(fill="x", expand=True)

            if not buscar in str(item.list_cells[4].cget("text")).replace(" ","").lower():

                item.pack_forget()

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

    #------------------------------- Hospedagens -----------------------------------------------------------------------------------------------------------------/

    def Click_btn_HospedagemEditar(self):

        from Forms.F_EditarHospedagem import F_EditarHospedagem

        self.FormAbrir_Click(F_EditarHospedagem)

    #---------------------------------------------------------------------------------------------------\

#-----------------------------------------------------------------------------------------------------------\