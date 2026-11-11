
import streamlit as st
from algorithms import factorial_trace, fibonacci_trace

st.set_page_config(
    page_title="Recursive Algorithm Lab",
    page_icon="🌳",
    layout="wide"
)

st.title("🌳 Recursive Algorithm Trace and Recurrence Lab")

st.write(
    "Explore recursive algorithms, visualize function calls "
    "and understand their time complexity."
)

st.sidebar.header("Algorithm Settings")

algorithm = st.sidebar.selectbox(
    "Select Algorithm",
    ["Factorial", "Fibonacci"]
)

if algorithm == "Factorial":
    n = st.sidebar.slider("Enter n", 1, 8, 4)
    result, nodes, edges, trace = factorial_trace(n)

    time_complexity = "O(n)"
    space_complexity = "O(n)"

else:
    n = st.sidebar.slider("Enter n", 0, 8, 5)
    result, nodes, edges, trace = fibonacci_trace(n)

    time_complexity = "O(2^n)"
    space_complexity = "O(n)"

st.header(f"{algorithm} of {n}")

col1, col2, col3 = st.columns(3)

col1.metric("Result", result)
col2.metric("Time Complexity", time_complexity)
col3.metric("Space Complexity", space_complexity)

st.subheader("1. Recursive Function Trace")

st.code("\n".join(trace), language="text")

st.subheader("2. Recursion Tree")

dot = """
digraph Recursion {
    rankdir=TB;
    node [shape=box, style=filled, fillcolor=lightblue];
"""

for i, node in enumerate(nodes):
    dot += f'n{i} [label="{node}"]; \n'

for parent, child in edges:
    dot += f"n{parent} -> n{child};\n"

dot += "}"

st.graphviz_chart(dot)

st.subheader("3. Complexity Analysis")

if algorithm == "Factorial":
    st.write("Recurrence Relation:")
    st.latex(r"T(n) = T(n-1) + O(1)")
    st.success("Time Complexity: O(n)")

else:
    st.write("Recurrence Relation:")
    st.latex(r"T(n) = T(n-1) + T(n-2) + O(1)")
    st.success("Time Complexity: O(2^n)")