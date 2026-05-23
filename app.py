import streamlit as st
st.title('Império Motors')
st.sidebar.title('Escolha Seu Modelo')
st.sidebar.image('logo.png')

carros = ['BMW', 'Saveiro', 'porsche', 'Fusca', 'Parati']

opcao = st.sidebar.selectbox('selecione o carro alugado', carros)


st.image(f'{opcao}.png')
st.markdown(f'## Você alugou o modelo: {opcao}')
st.markdown('---')

dias = st.text_input(f'Por quantos dias o {opcao} foi alugado?')
km = st.text_input(f'Quantos km você rodou com o {opcao}?')