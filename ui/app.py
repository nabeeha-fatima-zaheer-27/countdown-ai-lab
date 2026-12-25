import streamlit as st

from engine.boards import random_board
from solvers.bfs import bfs
from solvers.dfs import dfs
from solvers.hill_climbing import hill_climbing
from solvers.ids import ids

DEFAULTS = [25, 50, 75, 100, 3, 6]

for i, n in enumerate(DEFAULTS):
    st.session_state.setdefault(f"n{i}", n)
st.session_state.setdefault("target", 952)

def fill_random():
    numbers, target = random_board()
    for i, n in enumerate(numbers):
        st.session_state[f"n{i}"] = n
    st.session_state["target"] = target

st.title("Countdown AI Lab")

columns = st.columns(6)
numbers = [col.number_input(f"No. {i + 1}", 1, 100, key=f"n{i}")
           for i, col in enumerate(columns)]
target = st.number_input("Target", 1, 999, key="target")

st.button("Random Board", on_click=fill_random)

if st.button("Solve", type="primary"):
    for solve in (bfs, dfs, ids, hill_climbing):
        r = solve(numbers, target, max_nodes=50_000, time_limit=2.0)
        st.write(f"**{r.algorithm}**: {r.status}, value {r.best_value}, error {r.error}")
        st.code(r.expression)