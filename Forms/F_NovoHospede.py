
# Impotarções

from typing import TYPE_CHECKING
from Forms.F_NovoHospedeDesign import Form
from Banco.Banco import Banco
from tkinter import messagebox
from Modelos.Tabelas import Tabelas as tb

if TYPE_CHECKING:

    from Forms.Views.V_Hospedes import V_Hospedes

#-------------------------------------- F_NovoHospede ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------/

class F_NovoHospede(Form):

    def __init__(self, master, vp: "V_Hospedes"):
        
        self.InicializarComponentes(master)

        self.vp = vp
  
        self.F_Hosp.wait_window()

    #------------------ Metodos --------------------------------------------------------------------------------------------------------------------------------------------/

    def Click_btn_Confirmar(self):

        # Campo Nome

        ent = self.ent_Hospede

        if ent.get() == self.ent_Hospede_text:

            messagebox.showerror("Error", f"Nome do hospede não foi definido")
            if ent.winfo_exists(): ent.focus_set()
            return

        if not ent.get().strip():

            messagebox.showerror("Error", f"Campo {self.lb_Hospede.cget('text')} não pode esta vazio")
            if ent.winfo_exists(): ent.focus_set()
            return

        if not ent.get().replace(" ", "").isalpha():

            messagebox.showerror("Error", f"Campo {self.lb_Hospede.cget('text')} não pode ter números ou caracters especiais")
            if ent.winfo_exists(): ent.focus_set()
            return

        if "  " in ent.get().strip():

            messagebox.showerror("Error", f"Campo {self.lb_Hospede.cget('text')} não pode espaços duplos")
            if ent.winfo_exists(): ent.focus_set()
            return

        if len(ent.get().strip()) > 200:

            messagebox.showerror("Error", f"Nome muito grande")
            if ent.winfo_exists(): ent.focus_set()
            return

        for item in self.vp.flt_Hospede.listLinhas:

            if  self.ent_Hospede.get().replace(" ","").lower() == str(item.dados[tb.Hospedes.t_Nome]).replace(" ", "").lower():

                messagebox.showerror("Error", "Hóspede já registrado com esse nome")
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

                if str(hosp[tb.Hospedes.t_Nome]).replace(" ", "").lower() != self.ent_Hospede.get().replace(" ", "").lower(): continue
                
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
                    self.F_Hosp.destroy()

                return

        # Adicionando dados

        hospId = Banco.AddDado(

            tabela=tb.Hospedes.tabela, 

            dados={
            
                tb.Hospedes.t_Nome : self.ent_Hospede.get().strip(),
                
            }            
        )

        hosp = self.vp.flt_Hospede.AddItem(str(hospId), self.ent_Hospede.get().strip())
        
        hospedes = Banco.GetDados(
            
            tabela= tb.Hospedes.tabela,

            params={
            
                tb.Hospedes.n_Id : hospId

            }

        )

        hosp.dados = hospedes[0]

        self.F_Hosp.destroy()

    #----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------\

#----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------\
