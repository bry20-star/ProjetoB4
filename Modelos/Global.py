
# importações

import tkinter as tk
from CustomComps.CustomComps import CustomComps as cc

#------------------------------- Global ------------------------------------------------------------------------------------------------------------------------------------------------/

class Global():

	@staticmethod
	def BuscarEntry(ent: tk.Entry, flt: cc.FrameList, idCell: int, textoInicial = None):

		if textoInicial != None:

			if ent.get() == textoInicial: return

		for linha in flt.listLinhas:

			linha.pack_forget()
            
		for linha in flt.listLinhas:

			if ent.get().replace(" ","").lower() in str(linha.list_cells[idCell].cget("text")).replace(" ","").lower():
     
				linha.pack(side="top", fill="x")

		flt.AtualizarLinhas()

#------------------------------------------------------------------------------------------------------------\