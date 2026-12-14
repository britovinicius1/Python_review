#%%
import pandas as pd

df = pd.read_csv("exemplo.csv")
# %%

df_filtrado = df[df["estado"]=='SP']
df_filtrado
# %%
