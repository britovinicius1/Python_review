#%%
from src.interface.classes.csv_class import CsvProcessor
#%%
arquivo_csv = "./exemplo.csv"
filtro = 'estado'
limite = 'SP'
arquivo_csv = CsvProcessor(arquivo_csv)
arquivo_csv.carregar_csv()
arquivo_csv.filtrar_por(filtro, limite)
df_ajustado = arquivo_csv.sub_filtro('preço', '10,50')
df_ajustado


 # %%
arquivo_csv = "./exemplo.csv"
arquivo = CsvProcessor(arquivo_csv)
arquivo.carregar_csv()
df = arquivo.filtrar_por(['estado', 'preço'], ['SP', '10,50'])
# %%
df
# %%
## estudar recursividade
