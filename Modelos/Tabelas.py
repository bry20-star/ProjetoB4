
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
        t_Conta = "t_NameHospede"
        t_Nome = "t_NameHospede"
        t_TipoCobranca = "t_TipoCobranca"
        n_IdQuarto = "n_IdQuarto"
        n_IdReserva = "n_IdReserva"
        t_Obs = "t_HospedeObs"
        t_Status = "t_HospedeStatus"

        #----------------- Valores -----------------/

        # Tipo Conbrança

        diaria = {
            
            "view":"Diaria",
            "value":"D"
            
        }

        mensal = {
        
            "view":"Mensal",
            "value":"M"
            
        }

        anual = {
            
            "view":"Anual",
            "value":"A"
        }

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
        t_Status = "t_EstadoQuarto"
        t_Tipo = "t_TipoQuarto"
        n_Cap = "n_CapQuarto"
        n_QtdeHosp = "n_QtdeHospede"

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
        n_IdHosp = "n_IdHospedeResponsavel"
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

        bloqueado = {
            
            "view":"Bloqueado", 
            "value":"B"
            
        }

        status = (
            
            bloqueado,
            bloqueado,
            bloqueado

        )

    #-----------------------------------------------------------------------\

#-------------------------------------------------------------------------------------\