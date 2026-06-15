import streamlit as st

st.title("INFA-GUARD Simulator")

beta = st.slider(
    "Infection Rate β",
    0.0,
    1.0,
    0.5
)

trust = st.slider(
    "Trust τ",
    0.0,
    1.0,
    0.5
)

detection = st.slider(
    "Detection d",
    0.0,
    1.0,
    0.3
)

recovery = st.slider(
    "Recovery r",
    0.0,
    1.0,
    0.2
)

if st.button("Run Simulation"):
    st.write(beta)