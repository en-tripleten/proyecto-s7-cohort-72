import streamlit as st
import pandas as pd
import plotly.express as px

datos = pd.read_csv('datos/vehicles_us.csv')

st.header('Analisis de anuncios de autos')

st.dataframe(datos)

hist_check = st.checkbox('Mostrar histograma')

if hist_check:
    st.write('Histograma: Distribucion del odometro en autos de venta')

    min = datos['odometer'].min()
    max = datos['odometer'].max()

    rango = st.slider(
        'Selecciona un rango para el grafico de distribucion',
        min_value=min,
        max_value=max,
        value=(min, max)
    )

    datos_filtrado = datos.query(f'odometer >= {rango[0]} and odometer <= {rango[1]}')

    fig = px.histogram(datos_filtrado, x='odometer')

    st.plotly_chart(fig)