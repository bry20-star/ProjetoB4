
# importações 

from re import S
from tkinter.ttk import Style

from Banco.Banco import Banco
from Forms.F_PrincipalDesign import Form
from Forms.F_EditarHospede import F_EditarHospede
from Forms.F_HospedeObs import F_HospedeObs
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

            self.lb_LoginNome.config(text="Logar")

        self.itemAtualQuarto = None

        # Frame Hospedes

        self.flt_Hospede.AddColuna("ID", "Hóspede", "Tipo Cobrança", "Quarto")

        dados = Banco.DQL(f"""

            SELECT *,

                    CASE

                        WHEN {tb.Hospede.t_TipoCobranca} = '{ tb.Hospede.anual["value"] }' THEN '{ tb.Hospede.anual["view"] }' 
                        WHEN {tb.Hospede.t_TipoCobranca} = '{ tb.Hospede.mensal["value"] }' THEN '{ tb.Hospede.mensal["view"] }' 
                        WHEN {tb.Hospede.t_TipoCobranca} = '{ tb.Hospede.diaria["value"] }' THEN '{ tb.Hospede.diaria["view"] }'
                    
                    END as 'tipo'
                    
            FROM 

                {tb.Hospede.tabela} as 'tbh'
                    
            INNER JOIN {tb.Quarto.tabela} as 'tbq' ON tbq.{tb.Quarto.n_Id} = tbh.{tb.Hospede.n_IdQuarto}
               
            WHERE

                tbh.{ tb.Hospede.t_Status} != '{tb.Hospede.inativo["value"] }'

        """)

        for i, dado in  enumerate(dados):

            self.flt_Hospede.AddItem(dado[tb.Hospede.n_Id], dado[tb.Hospede.t_Nome], dado["Tipo"], dado[tb.Quarto.t_Nome])
            self.flt_Hospede.listLinhas[i].dados = dado

        self.flt_Hospede.SetColuna(colunaId=0, peso=1)
        self.flt_Hospede.SetColuna(colunaId=1, peso=3)
        self.flt_Hospede.SetColuna(colunaId=2, peso=1)
        self.flt_Hospede.SetColuna(colunaId=3, peso=1)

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

        dados = Banco.DQL(f"""
        
            SELECT *
            
            FROM

                { tb.Reservas.tabela } as 'tbr'

            INNER JOIN

                { tb.Hospede.tabela } as 'tbh' ON tbr.{ tb.Reservas.n_IdHosp } = tbh.{ tb.Hospede.n_Id },
                { tb.Quarto.tabela } as 'tbq' ON tbr.{ tb.Reservas.n_IdQuarto } = tbq.{ tb.Quarto.n_Id }

            WHERE

                tbr.{tb.Reservas.t_Status } != '{tb.Reservas.inativo["value"]}'

        """)


        for dado in dados:

            self.flt_Reserva.AddItem(
                
                dado[ tb.Reservas.n_Id ],
                dado[ tb.Quarto.t_Nome ],
                dado[ tb.Reservas.t_DataEntrda ],
                dado[ tb.Reservas.t_DataSaida ],
                dado[ tb.Hospede.t_Nome ]

            ).dados = dado

        # Combo box

        self.cbb_FiltroReserva.ent_Box.config(state="readonly")

        self.cbb_FiltroReserva.AddItem({
        
            "Todos" : "all", 

        })

        #---------------------------------------------------------------------\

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

                SELECT *,

                    CASE

                        WHEN {tb.Hospede.t_TipoCobranca} = '{ tb.Hospede.anual["value"] }' THEN '{ tb.Hospede.anual["view"] }'
                        WHEN {tb.Hospede.t_TipoCobranca} = '{ tb.Hospede.mensal["value"] }' THEN '{ tb.Hospede.mensal["view"] }'
                        WHEN {tb.Hospede.t_TipoCobranca} = '{ tb.Hospede.diaria["value"] }' THEN '{ tb.Hospede.diaria["view"] }'
                    
                    END as 'tipo'
                    
                    FROM 

                        {tb.Hospede.tabela} as 'tbh'
                    
                    INNER JOIN {tb.Quarto.tabela} as 'tbq' ON tbq.{tb.Quarto.n_Id} = tbh.{tb.Hospede.n_IdQuarto}

				    WHERE {tb.Hospede.n_Id} = {hosp.dados[tb.Hospede.n_Id]}
                    
            """)

            hosp.dados = dados[0]

            self.flt_Hospede.RemoveItem(hosp)

            # self.cbb_FiltroHosp_SelectItem(event=None)
            
    def btn_BuscarHospede_Click(self):

        if self.ent_BuscarHospede.get() == "" or self.ent_BuscarHospede.get() == "Buscar:" : 

            for item in self.flt_Hospede.listLinhas:

                item.pack_forget()

            for item in self.flt_Hospede.listLinhas:

                item.pack(fill="x", expand=True)
            
            return

        for item in self.flt_Hospede.listLinhas:

            item.pack(fill="x", expand=True)

            if not self.ent_BuscarHospede.get().lower() in str(item.dados[tb.Hospede.t_Nome]).lower():

                item.pack_forget()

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
        
            SELECT *,

                count(tbh.{tb.Hospede.n_Id}) as qtde

            FROM

                { tb.Quarto.tabela } as tbq

            INNER JOIN
           
                { tb.Hospede.tabela } as tbh ON tbh.{ tb.Hospede.n_IdQuarto } = tbq.{tb.Quarto.n_Id}

            WHERE

                tbh.{tb.Hospede.n_IdQuarto} = {item.dados[ tb.Quarto.n_Id ]}

        """)

        if quarto[0]["qtde"] > item.dados[tb.Quarto.n_Cap]:

            messagebox.showerror("Error", f"Esse quarto tem hóspedes além da capacidade - {quarto[0]['qtde']}")
            return

        if  quarto[0]["qtde"] == 0:

            self.nud_QuartoCap.SetValueMin(1)

        else:

            self.nud_QuartoCap.SetValueMin(quarto[0]["qtde"])

        self.nud_QuartoCap.SetValue(item.dados[tb.Quarto.n_Cap])

    def KeyRelease_ent_QuartoBusca(self, event):

        buscar = self.ent_QuartoBusca.get().replace(" ","").lower()

        for item in self.flt_Quarto.listLinhas:

            item.pack_forget()

        for item in self.flt_Quarto.listLinhas:

            if buscar in str(item.dados[tb.Quarto.t_Nome]).replace(" ","").lower():

                item.pack(fill="x", expand=True)

    def Click_btn_RemoverQuarto(self):

        if not self.itemAtualQuarto:

            messagebox.showerror("Error", "Nenhum Quarto selecionador")
            return

        if not messagebox.askyesno("Excluir Quarto", "Deseja Remover esses quartos?"): return

        for hosp in self.flt_Hospede.listLinhas:

            for quarto in self.flt_Quarto.listSelectLinhas:

                if hosp.dados[tb.Quarto.n_Id] == quarto.dados[tb.Quarto.n_Id]:
                
                    messagebox.showerror(f"não foi possivel Remover o quarto", f"Existem hóspedes hospedados nesse quarto ({quarto.dados[tb.Quarto.t_Nome]})")
                    return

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

        for item in self.flt_Hospede.listLinhas:
           
            if item.dados[tb.Hospede.n_IdQuarto] == int(self.ent_QuartoId.get()):

                item.list_cells[3].config(text=self.ent_QuartoNome.get().strip())

        messagebox.showinfo("Salvor", "Quarto salvor com sucesso")

    #--------------------------------------------------------------------------------------------------------------------\

    #--------------------- frame Reservas --------------------------------------------------------------------------------------------------------------------------/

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

            if not buscar in str(item.dados[tb.Hospede.t_Nome]).replace(" ","").lower():

                item.pack_forget()

    def Click_btn_ReservaExcluir(self):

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

#-----------------------------------------------------------------------------------------------------------\