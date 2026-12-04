# Importações

from Forms.F_HospedeObsDesign import Form 
from Banco.Banco import Banco
from Modelos.Tabelas import Tabelas as tb
from tkinter import messagebox
from typing import TYPE_CHECKING    

if TYPE_CHECKING:
    
    from Forms.F_Principal import F_principal

#--------------------------------- F_HospedeObs --------------------------------------------------------------------------------------------------------------------------------------------/
 
class F_HospedeObs(Form):

    def __init__(self, master, fp: "F_principal"):
       
        self.InicializarComponentes(master)

        self.fp = fp
        self.itemAtual = self.fp.flt_Hospede.linhaAtual

        if fp.flt_Hospede.linhaAtual.dados[tb.Hospedes.t_Obs]:

            self.txt_HospObs.insert("1.0", fp.flt_Hospede.linhaAtual.dados[tb.Hospedes.t_Obs])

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
            dadoId= self.itemAtual.dados[tb.Hospedes.n_Id],

            dados = {
            
                tb.Hospedes.t_Obs: txt

            }

        )

        dados = Banco.DQL(f"""

            SELECT *
                    
                FROM 

                    {tb.Hospedes.tabela} as 'tbh'

				WHERE {tb.Hospedes.n_Id} = {self.itemAtual.dados[tb.Hospedes.n_Id]}
                    
        """)

        self.itemAtual.dados = dados[0]

        self.F_HospObs.destroy()

#--------------------------------------------------------------------------------------------------------------------------\