
#------------------ Tabelas --------------------------------------------------------------/

class Tabelas:

    #------------------- Usuario ---------------------------------------------------------------------------/

    class Usuario:

        # tabela

        tabela = "tb_Usuarios"

        # colunas

        n_Id = "n_IdUsuario"
        t_Conta = "t_ContaUsuario"
        t_Nome = "t_NameUsuario"
        n_Nivel = "n_Nivel"
        t_Senha = "t_SenhaUsuario"
            
    #---------------------------------------------------------------------\

    #--------------- Hospedes ----------------------------------------------------------/

    class Hospede:

        # tabela

        tabela = "tb_Hospedes"

        # culunas

        n_Id = "n_IdHospede"
        t_Nome = "t_NameHospede"
        t_Obs = "t_HospedeObs"
        t_Status = "t_HospedeStatus"

        #----------------- Valores -----------------/

        # Status

        status = {
            
            
        }

        ativo = {
            
            "view" : "Ativo",
            "value" : "A"

        }

        inativo = {
        
            "view" : "Inativo", 
            "value" : "I"

        }

        #----------------------------------\

    #----------------------------------------------------\

    #------------------- quartos ----------------------------------/

    class Quarto:

        # tabela 

        tabela = "tb_Quartos"

        # Colunas

        n_Id = "n_IdQuarto"
        t_Nome = "t_NameQuarto"
        t_Status = "t_StatusQuarto"
        t_Tipo = "t_TipoQuarto"
        n_Cap = "n_CapQuarto"

        #----------- valores --------------------/

        # Tipo

        standard = {
            
            "view":"Standard", 
            "value":"D"
            
        }

        luxo = {
            
            "view":"Luxo",
            "value":"O"
            
        }

        suite = {
            
            "view":"Suíte", 
            "value":"E"
            
        }

        # status

        disponivel = {
            
            "view":"Disponível", 
            "value":"D"
            
        }

        oculpado = {
            
            "view":"Oculpado",
            "value":"O"
            
        }

        manutencao = {
            
            "view":"Manutenção", 
            "value":"M"
            
        }

        inativo = {
            
            "view":"Inativo", 
            "value":"I"
            
        }

        ativo = {
            
            "view":"Ativo",
            "value":"A"
            
        }

        #----------------------------\

    #---------------------------------------------------\

    #----------------------- Reservas ----------------------------------------------/

    class Reservas:
        
        # tabela

        tabela = "tb_Reservas"

        # campos

        n_Id = "n_IdReserva"
        n_IdQuarto = "n_IdQuarto"
        t_DataEntrda = "t_DataEntrada"
        t_DataSaida = "t_DataSaida"
        t_Status = "t_Status"

        # status

        inativo = {
            
            "view":"Inativo", 
            "value":"I"
            
        }

        ativo = {
            
            "view":"Ativo",
            "value":"A"
            
        }

    #-----------------------------------------------------------------------\

    #-------------------- Hospedagens ------------------------------------------------------------/

    class Hospedagens():

        tabela = "tb_Hospedagens"

        n_Id = "n_IdHospedagem"
        n_IdQuarto = "n_IdQuarto"
        t_DataEntrada = "t_DataEntrada"
        t_DataSaida = "t_DataSaida"
        t_Status = "t_StatusHospedagem"

        # status

        inativo = {
            
            "view":"Inativo", 
            "value":"I"
            
        }

        ativo = {
            
            "view":"Ativo",
            "value":"A"
            
        }

    #-----------------------------------------------------------------------------\

    #----------------------- HospedesReservas ----------------------------------------------/

    class HospedesReservas:
        
        # tabela

        tabela = "tb_HospedesReservas"

        # campos

        n_IdReserva = "n_IdReserva"
        n_IdHosp = "n_IdHospede"
        b_Reseponsavel = "b_HospedeResponsavel"

    #-----------------------------------------------------------------------\

    #----------------------- HospedesHospedagens ----------------------------------------------/

    class HospedesHospedagens:
        
        # tabela

        tabela = "tb_HospedesHospedagens"

        # campos

        n_IdHospedagem = "n_IdHospedagem"
        n_IdHosp = "n_IdHospede"
        b_Reseponsavel = "b_HospedeResponsavel"

    #-----------------------------------------------------------------------\

#-------------------------------------------------------------------------------------\