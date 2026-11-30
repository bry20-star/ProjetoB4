
# importações

from Forms.F_EditarHospedagemDesign import Form
from Banco.Banco import Banco
from Modelos.Tabelas import Tabelas as tb

#--------------------------------------- F_EditarHospedagem ----------------------------------------------------------------------------------------------------------------/

class F_EditarHospedagem(Form):

    def __init__(self, master, fp):

        self.InicializarComponentes(master)

        self.F_Hospedagem.wait_window()

#--------------------------------------------------------------------------------------------------------------\