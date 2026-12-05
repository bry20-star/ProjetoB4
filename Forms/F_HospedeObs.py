# Importações

from Forms.F_HospedeObsDesign import Form 
from Banco.Banco import Banco
from Modelos.Tabelas import Tabelas as tb
from tkinter import messagebox
from typing import TYPE_CHECKING    

if TYPE_CHECKING:
    
    from Forms.Views.V_Hospedes import V_Hospedes

#--------------------------------- F_HospedeObs --------------------------------------------------------------------------------------------------------------------------------------------/
 
class F_HospedeObs(Form):

    def __init__(self, master, vp: "V_Hospedes"):
       
        self.InicializarComponentes(master)

        self.vp = vp
        self.linhaAtual = self.vp.flt_Hospede.listSelectLinhas[0]

        if vp.flt_Hospede.linhaAtual.dados[tb.Hospedes.t_Obs]:

            self.txt_HospObs.insert("1.0", vp.flt_Hospede.linhaAtual.dados[tb.Hospedes.t_Obs])

        self.F_HospObs.wait_window()

    def btn_Salvar_Click(self):

        if not messagebox.askyesno("Salvar", "Desejar salvar as alterações?"): return 

        txt = self.txt_HospObs.get("1.0", "end-1c").strip()

        if not txt:

            messagebox.showerror("Error", "Texto não pode está vazio")
            if self.txt_HospObs.winfo_exists(): self.txt_HospObs.focus_set()
            return

        Banco.SetDado(
            
            tabela= tb.Hospedes.tabela,
            idKey= tb.Hospedes.n_Id,
            dadoId= self.linhaAtual.dados[tb.Hospedes.n_Id],

            dados = {
            
                tb.Hospedes.t_Obs: txt

            }

        )

        hosp = Banco.GetDados(
        
            tabela= tb.Hospedes.tabela,

            params={
                
                tb.Hospedes.n_Id : self.linhaAtual.dados[tb.Hospedes.n_Id]
                
            }

        )[0]

        self.linhaAtual.dados = hosp

        self.F_HospObs.destroy()

#--------------------------------------------------------------------------------------------------------------------------\