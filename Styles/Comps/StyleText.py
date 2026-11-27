
# importações

import tkinter as tk
from Styles.StyleManager import StyleManager as sm
from Styles.Tema import Config 

#----------------------- StyleText -----------------------------------------------------------------------------------------------------------------------------/

class StyleText():

	#-------------------- Flat --------------------------------------------------------------------------/

	def Flat(comp: tk.Text):

		tema = Config.tema

		sm.Registra(
			
			comp = comp,
			met = StyleText.Flat

		)

		comp.config(
			
			bg=tema.primario, 
			fg=tema.texto, 
			relief="flat"

		)

	#------------------------------------------------------------------------\