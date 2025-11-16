import streamlit as st

st.title("Calculadora de sueldo por horas y kilómetros")

st.write(
    "Introduce las horas trabajadas y los kilómetros recorridos, "
    "y te diré cuánto tienes que cobrar por cada concepto."
)

horas = st.number_input(
    "Horas trabajadas",
    min_value=0.0,
    step=0.5,
    format="%.2f"
)

kilometros = st.number_input(
    "Kilómetros recorridos",
    min_value=0.0,
    step=1.0,
    format="%.2f"
)

if st.button("Calcular sueldo"):
    if horas == 0 and kilometros == 0:
        st.warning("Introduce al menos horas o kilómetros para calcular el sueldo.")
    else:
        sueldo_horas = horas * 8.75
        sueldo_km = kilometros * 0.07 * 1.35

        sueldo_horas_red = round(sueldo_horas, 2)
        sueldo_km_red = round(sueldo_km, 2)

        st.success(
            f"Tienes que cobrar **{sueldo_horas_red} €** por las horas "
            f"y **{sueldo_km_red} €** por los kilómetros."
        )
