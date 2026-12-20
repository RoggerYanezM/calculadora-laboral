import streamlit as st

# --- Constantes: VERIFICA estos valores vigentes en gob.pe / MTPE antes de publicar ---
RMV = 1130                          # Remuneración Mínima Vital (S/)
ASIGNACION_FAMILIAR = RMV * 0.10    # 10% de la RMV
BONIFICACION_EXTRAORDINARIA = 0.09  # 9% (equivale al aporte a EsSalud)
LIMITE_GRATIS = 3                   # cálculos gratis por sesión

st.set_page_config(page_title="Calculadora de Gratificación Perú", page_icon="🧮")
st.title("🧮 Calculadora de Gratificación (Perú)")
st.caption("Régimen laboral general. Es una estimación referencial, no asesoría legal.")

# Contador de usos para el límite gratuito
if "usos" not in st.session_state:
    st.session_state.usos = 0

# --- Datos de entrada ---
sueldo = st.number_input("Sueldo básico mensual (S/)", min_value=0.0, step=50.0)
tiene_asignacion = st.checkbox("Recibo asignación familiar")
variables = st.number_input(
    "Promedio mensual de variables: comisiones, horas extra (S/)",
    min_value=0.0, step=10.0,
)
semestre = st.selectbox("Gratificación de", ["Julio (ene–jun)", "Diciembre (jul–dic)"])
meses = st.slider("Meses completos trabajados en el semestre", 0, 6, 6)

# --- Cálculo ---
if st.button("Calcular"):
    if st.session_state.usos >= LIMITE_GRATIS:
        st.warning(
            "Llegaste al límite de cálculos gratuitos. "
            "Pronto: plan Pro con cálculos ilimitados y PDF detallado."
        )
    else:
        st.session_state.usos += 1

        remuneracion = sueldo + (ASIGNACION_FAMILIAR if tiene_asignacion else 0) + variables
        gratificacion = remuneracion / 6 * meses
        bonificacion = gratificacion * BONIFICACION_EXTRAORDINARIA
        total = gratificacion + bonificacion

        st.subheader(f"Resultado – gratificación de {semestre.split(' ')[0]}")
        col1, col2, col3 = st.columns(3)
        col1.metric("Gratificación", f"S/ {gratificacion:,.2f}")
        col2.metric("Bono 9%", f"S/ {bonificacion:,.2f}")
        col3.metric("Total a recibir", f"S/ {total:,.2f}")

        with st.expander("¿Cómo se calculó?"):
            st.write(f"Remuneración computable: S/ {remuneracion:,.2f}")
            st.write(f"Gratificación = remuneración ÷ 6 × {meses} meses = S/ {gratificacion:,.2f}")
            st.write(f"Bonificación extraordinaria = 9% de la gratificación = S/ {bonificacion:,.2f}")

        st.caption(f"Cálculos gratis usados: {st.session_state.usos}/{LIMITE_GRATIS}")