import sqlite3
from Modelos.Tabelas import Tabelas as tb
import os

class Banco:

    nomeBanco = "bd_Sistema.db"
    caminho = os.path.dirname(os.path.abspath(__file__))
    caminhoBanco = os.path.join(caminho, nomeBanco)

    @staticmethod
    def __ConnectionBanco():

        connect = sqlite3.connect(Banco.caminhoBanco)
        connect.row_factory = sqlite3.Row
        return connect

    @staticmethod
    def GetHospedagens(hospedagemId: int = None): 

        where = f"tbhh.{tb.HospedesHospedagens.n_IdHospedagem} = tbhd.{tb.Hospedagens.n_Id} AND tbhh.{tb.HospedesHospedagens.b_Reseponsavel}"

        if hospedagemId:

            where = f"tbhd.{tb.Hospedagens.n_Id} = {hospedagemId} AND " + where 

        hosdagens = Banco.DQL(f"""
        
            SELECT *    

            FROM {tb.Hospedagens.tabela} as tbhd

            INNER JOIN {tb.HospedesHospedagens.tabela} as tbhh ON tbhh.{tb.HospedesHospedagens.n_IdHospedagem} = tbhd.{tb.Hospedagens.n_Id}

            INNER JOIN {tb.Hospedes.tabela} as tbh ON tbh.{tb.Hospedes.n_Id} = tbhh.{tb.HospedesHospedagens.n_IdHosp}

            INNER JOIN {tb.Quartos.tabela} as tbq ON tbq.{tb.Quartos.n_Id} = tbhd.{tb.Hospedagens.n_IdQuarto}

            WHERE {where}

        """)

        return hosdagens

    @staticmethod
    def GetQuartos(idQuarto: int = None):

        where = f"{tb.Quartos.b_Ativo}"

        if idQuarto:

            where = f"{tb.Quartos.n_Id} = {idQuarto} AND " + where

        quartos = Banco.DQL(f"""
        
            SELECT *,

                CASE 

                    WHEN {tb.Quartos.t_Tipo} = ? THEN ?
                    WHEN {tb.Quartos.t_Tipo} = ? THEN ?
                    WHEN {tb.Quartos.t_Tipo} = ? THEN ?

                END as 'tipo',

                CASE 

                    WHEN {tb.Quartos.t_Status} = ? THEN ?
                    WHEN {tb.Quartos.t_Status} = ? THEN ?
                    WHEN {tb.Quartos.t_Status} = ? THEN ?

                END as 'status'

            FROM {tb.Quartos.tabela} 

            WHERE {where}
        
        """, 
        
            valores=(
                
                tb.Quartos.standard["value"],
                tb.Quartos.standard["view"],

                tb.Quartos.luxo["value"],
                tb.Quartos.luxo["view"],

                tb.Quartos.suite["value"],
                tb.Quartos.suite["view"],

                tb.Quartos.disponivel["value"],
                tb.Quartos.disponivel["view"],

                tb.Quartos.oculpado["value"],
                tb.Quartos.oculpado["view"],

                tb.Quartos.manutencao["value"],
                tb.Quartos.manutencao["view"],

            )
        
        )

        return quartos

    @staticmethod
    def DML(query: str):
        
        with Banco.__ConnectionBanco() as conexao:

            curso = conexao.cursor()
            curso.execute(query)

    @staticmethod
    def DQL(query: str, valores = None):

        with Banco.__ConnectionBanco() as conexao:
            
            curso = conexao.cursor()

            if valores == None:

                curso.execute(query)

            else:

                curso.execute(query, valores)

            return curso.fetchall()

    @staticmethod
    def DeleteDado(dadoId: int, tabela: str, idKey: str):

        with Banco.__ConnectionBanco() as conexao:

            curso = conexao.cursor()
            curso.execute(f"DELETE FROM {tabela} WHERE {idKey} == {dadoId}")
            conexao.commit()

    @staticmethod
    def SetDado(dadoId: int, tabela: str, idKey:str, dados: dict):

        with Banco.__ConnectionBanco() as conexao:

            curso = conexao.cursor()
            
            listKeys = ", ".join([f"{key} = ?" for key in dados.keys()])

            cmd = f"UPDATE {tabela} SET {listKeys} WHERE {idKey} == ?"

            valores = list(dados.values()) + [dadoId]

            curso.execute(cmd, valores)
            conexao.commit()

    @staticmethod
    def GetDados(tabela: str, idKey: str = "", dadoÌd: int = -1, params: dict = None):

        with Banco.__ConnectionBanco() as conexao:

            curso = conexao.cursor()

            if idKey != "":

                cmd = f"SELECT * FROM {tabela} WHERE {idKey} = ?"
                valor = (dadoÌd,)

            elif params:

                listKeys = " = ? AND ".join(params.keys()) + " = ?"
                cmd = f"SELECT * FROM {tabela} WHERE {listKeys}"
                valor = tuple(params.values())

            try:

                curso.execute(cmd, valor)
                return curso.fetchall()

            except:

                return None

    @staticmethod
    def AddDado(tabela: str, dados: dict):

        with  Banco.__ConnectionBanco() as conexao:

            listKeys = ", ".join(dados.keys())
            listValues = ", ".join(["?"] * len(dados.values()))

            curso = conexao.cursor()

            cmd = f"INSERT INTO {tabela} ({listKeys}) VALUES ({listValues})"

            curso.execute(cmd, tuple(dados.values()))

            conexao.commit()
                
            return curso.lastrowid
