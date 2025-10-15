# app.py (VERSÃO FINAL DE PRODUÇÃO)

import streamlit as st
import datetime
import pytz

# --- Constantes ---
TEMPO_CICLO_MINUTOS = 90
TEMPO_PARA_ADORMECER_MINUTOS = 15

# --- Interface ---
st.title("Calculadora de Ciclos de Sono 😴")
st.write("Uma aplicação web para otimizar seu sono.")

horario_despertar_input = st.time_input(
    "Qual horário você gostaria de acordar?",
    value=datetime.time(7, 30)
)

if st.button("Calcular Horários Ideais"):
    
    # --- Lógica de Conversão de Fuso Horário ---
    fuso_horario_brasil = pytz.timezone("America/Sao_Paulo")
    agora_utc = datetime.datetime.now(pytz.utc)
    agora = agora_utc.astimezone(fuso_horario_brasil)
    
    # --- Lógica Principal do Cálculo ---
    tempo_adormecer = datetime.timedelta(minutes=TEMPO_PARA_ADORMECER_MINUTOS)
    hora_limite_para_dormir = agora + tempo_adormecer
    
    despertar_final = datetime.datetime.combine(agora.date(), horario_despertar_input)
    despertar_final = fuso_horario_brasil.localize(despertar_final)

    if despertar_final < agora:
        despertar_final += datetime.timedelta(days=1)
        
    st.info(f"Para acordar às {despertar_final.strftime('%H:%M')}, considerando que você pode adormecer a partir de {hora_limite_para_dormir.strftime('%H:%M')}.")
    
    # --- Lógica de Simulação e Apresentação ---
    horarios_para_dormir = []
    horario_ciclo_atual = despertar_final
    duracao_ciclo = datetime.timedelta(minutes=TEMPO_CICLO_MINUTOS)
    while True:
        horario_ciclo_atual -= duracao_ciclo
        if horario_ciclo_atual < hora_limite_para_dormir:
            break
        horarios_para_dormir.append(horario_ciclo_atual)

    if not horarios_para_dormir:
        st.warning("Não há tempo suficiente para completar nem mesmo um ciclo de sono.")
    else:
        horarios_para_dormir.reverse()
        num_ciclos = len(horarios_para_dormir)
        st.success(f"Você tem tempo para {num_ciclos} ciclo(s) de sono completos.")
        st.write("Tente adormecer em um dos seguintes horários para acordar renovado(a):")
        for i, horario in enumerate(horarios_para_dormir):
            ciclos_correspondentes = num_ciclos - i
            st.markdown(f"**- {horario.strftime('%H:%M')}** (para um total de **{ciclos_correspondentes} ciclos**)")