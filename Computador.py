import streamlit as st  

print('===calculadora de PC===')
cpu = st.number_input('Valor do processado: ',min_value=0.0)
cooler = st.number_input('Valor do cooler: ',min_value=0.0)
ram= st.number_input('Valor da memória ram: ',min_value=0.0)
fonte = st.number_input('Valor da fonte: ',min_value=0.0)
ssd = st.number_input('Valor do ssd: ',min_value=0.0)
gabinete = st.number_input('Valor gabinete: ',min_value=0.0)
teclado = st.number_input('Valor do teclado: ',min_value=0.0)
monitor = st.number_input('Valor do monitor: ',min_value=0.0)
mouse = st.number_input('Valor do mouse: ',min_value=0.0)
fone = st.number_input('Valor do fone: ',min_value=0.0)

total = (
    cpu +
    cooler +
    ram +
    fonte +
    ssd +
    gabinete +
    teclado +
    monitor +
    mouse +
    fone
)

if st.button('Calcular Total'):
    st.success(f'💰 O valor total do PC é: R$ {total:.2f}')