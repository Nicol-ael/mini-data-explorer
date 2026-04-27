import streamlit as st
import pandas as pd

st.title('Mini data explorer')

df = pd.read_csv("datos.csv")

st.write("primeras filas:",df.head())
st.write ("Estadisticas:", df.describe())

columna = st.selectbox ("elige una columna", df.columns)
st.bar_chart(df[columna].value_counts())
