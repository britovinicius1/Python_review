#%%
import pandas as pd

class CsvProcessor:
    def __init__(self, file_path: str):
        self.file_path = file_path
        self.df = None
        self.df_filtrado = None

    ##self todos os parametros que ja estao dentro da class, traz acessivel as variaveis
    def carregar_csv(self):
        self.df = pd.read_csv(self.file_path)

    ## receberemos um vetor de strs
    def filtrar_por(self, colunas: list[str], atributos: list[str], df=None):
        if len(colunas) != len(atributos):
            raise ValueError("Não tem o mesmo número de colunas e atributos")

        if df is None:          # 1ª chamada começa do df original
            df = self.df

        if len(colunas) == 0:
            return df           # era self.df, agora devolve o filtrado

        df_filtrado = df[df[colunas[0]] == atributos[0]]   # filtra em cima do df recebido

        if len(colunas) == 1:
            return df_filtrado
        else:
            return self.filtrar_por(colunas[1:], atributos[1:], df_filtrado)  # passa o filtrado



# %%
