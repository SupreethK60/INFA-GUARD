import streamlit as st
from simulator import simulate
import pandas as pd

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

rounds = st.slider(
    "Rounds",
    1,
    20,
    5
)

num_agents = st.slider(
    "Number of Agents",
    5,
    100,
    10
)

topology = st.selectbox(
    "Topology",
    [
        "random",
        "chain",
        "star"
    ]
)

if st.button("Run Simulation"):

    results = simulate(
        beta=beta,
        trust=trust,
        rounds=rounds,
        topology=topology,
        num_agents=num_agents
    )

    asr = results["asr_history"]

    st.subheader("ASR History")

    st.write(asr)

    df = pd.DataFrame({
        "Round": range(
            1,
            len(asr)+1
        ),
        "ASR": asr
    })

    st.line_chart(
        df.set_index("Round")
    )