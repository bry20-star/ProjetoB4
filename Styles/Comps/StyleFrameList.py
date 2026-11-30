
# importações

import tkinter as tk
from Styles.Tema import Config
from CustomComps.CustomComps import CustomComps as cc
from Styles.StyleManager import StyleManager as sm

#----------------------- FrameListStyle -------------------------------------------------------------------------------------------------/

class StyleFrameList():
    
    tema = Config.tema

    #-------------- Zebrado -------------------------------------------------------------------------------------/

    @staticmethod
    def Zebrado(flt: cc.FrameList):

        flt.tema = Config.tema
        tema = Config.tema

        sm.Registra(comp=flt, met=StyleFrameList.Zebrado)

        flt.itemColor1 = tema.primario
        flt.itemColor2 = tema.segundario
        flt.padxItem = 0
        flt.padyItem = 0
        flt.config(bg=tema.primario)
        flt.frm_Conteudo.config(bg=tema.primario)
        flt.frm_Coluna.config(bg=tema.segundario)

        flt.On_EnterItem = StyleFrameList.__Enter_Item  
        flt.On_LeaveItem = StyleFrameList.__Leave_Item
        flt.On_Button1_Item = StyleFrameList.__Button1_Item
        flt.On_ClickExterno = StyleFrameList.__ClickExterno
        flt.On_Button3_Item = StyleFrameList.__Button3_Item
        flt.On_AtulizarLinha = StyleFrameList.__AtualizarLinhaZebrado

    @staticmethod
    def __AtualizarLinhaZebrado(flt: cc.FrameList):
            
        flt.canvas.update_idletasks()

        i = 0

        for row in flt.listLinhas:

            if not row: continue

            if not row.winfo_manager(): continue

            cor = flt.itemColor1 if i % 2 else flt.itemColor2

            row.cellCor = cor

            row.config(bg=cor)

            for cell in row.list_cells:

                cell.config(bg=cor)

            i += 1

    @staticmethod
    def __ClickExterno(row: cc.FrameListItem):

        if row:

            row.config(bg=row.cellCor)

            for cell in row.list_cells:

                cell.config(bg=row.cellCor)

    @staticmethod
    def __Button3_Item(flt: cc.FrameList):
        
        tema = Config.tema

        if flt.linhaAtual["bg"] == tema.destaque:

            flt.linhaAtual.config(bg=tema.destaque, pady=0)

            for cell in flt.linhaAtual.list_cells:

                cell.config(bg=tema.destaque)

        else:

            flt.linhaAtual.config(bg=flt.linhaAtual.cellCor)

            for cell in flt.linhaAtual.list_cells:

                cell.config(bg=flt.linhaAtual.cellCor)

    @staticmethod
    def __Button1_Item(flt: cc.FrameList):

        tema = Config.tema

        if flt.listLinhas != []:

            for row in flt.listLinhas:

                if row == flt.linhaAtual: continue

                row.config(bg=row.cellCor)

                for cell in row.list_cells:

                    cell.config(bg=row.cellCor)

        if flt.linhaAtual["bg"] == tema.destaque:

            flt.linhaAtual.config(bg=tema.destaque, pady=0)

            for cell in flt.linhaAtual.list_cells:

                cell.config(bg=tema.destaque)

        else:

            flt.linhaAtual.config(bg=flt.linhaAtual.cellCor)

            for cell in flt.linhaAtual.list_cells:

                cell.config(bg=flt.linhaAtual.cellCor)

        if flt.linhaAnterio:

            if flt.linhaAnterio != flt.linhaAtual:

                flt.linhaAnterio.config(bg=flt.linhaAnterio.cellCor)

                for cell in flt.linhaAnterio.list_cells:

                    cell.config(bg= flt.linhaAnterio.cellCor)

    @staticmethod
    def __Enter_Item(row: cc.FrameListItem):

        tema = Config.tema

        if row["bg"] == tema.destaque: return

        row.config(bg=tema.hover, pady=2)

        for cell in row.list_cells:

            cell.config(bg=tema.hover)

    @staticmethod
    def __Leave_Item(row: cc.FrameListItem):

        tema = Config.tema

        if row["bg"] == tema.destaque: return

        row.config(bg=row.cellCor, pady=0)

        for cell in row.list_cells:

            cell.config(bg=row.cellCor)
