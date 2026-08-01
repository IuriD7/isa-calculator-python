import plots as pl
import data as dt

try:
    altitude_step = int(input("Insira um fator de acrescimo de altitude (entre 0 e 2000)"))

    if 0 < altitude_step <= 2000:
        df =  dt.simulation(altitude_step)
    else:
        raise ValueError 
   
except ValueError:
    print("Insira uma altura válida.")

pl.plot_graphs(df)