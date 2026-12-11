import streamlit as st

st.title("Consulta rápida de equipos")

equipo = st.text_input("Buscar equipo")

if equipo:
    st.write(f"Buscando: {equipo}")
