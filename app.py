
import streamlit as st
import graphviz
from algorithms import (
    factorial_trace,
    fibonacci_trace,
    binary_search_trace,
    merge_sort_trace,
    quick_sort_trace
)

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="Recursion Lab",
    page_icon="🧠",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------

with open("assets/style.css") as f:
    st.markdown(
        f"<style>{f.read()}</style>",
        unsafe_allow_html=True
    )

# ---------------- SIDEBAR ----------------

st.sidebar.markdown("## 🧠 RECURSION LAB")
st.sidebar.caption("Algorithm Visualization Studio")
st.sidebar.divider()

algorithm = st.sidebar.selectbox(
    "SELECT ALGORITHM",
    [
        "Factorial",
        "Fibonacci",
        "Binary Search",
        "Merge Sort",
        "Quick Sort"
    ]
)

st.sidebar.markdown("---")
st.sidebar.markdown("### About")
st.sidebar.caption(
    "An interactive laboratory for exploring "
    "recursive algorithms, execution traces "
    "and computational complexity."
)

st.sidebar.markdown("---")

# ---------------- HEADER ----------------

st.markdown(
    '<div class="hero-title">Recursion Lab</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="hero-subtitle">'
    'Explore recursion. Visualize execution. Understand complexity.'
    '</div>',
    unsafe_allow_html=True
)

st.write("")

# ---------------- ALGORITHM INFORMATION ----------------

descriptions = {
    "Factorial": (
        "Linear Recursion",
        "Calculates the factorial of a number through repeated function calls.",
        "O(n)", "O(n)",
        "T(n) = T(n-1) + O(1)"
    ),
    "Fibonacci": (
        "Multiple Recursion",
        "Calculates Fibonacci numbers using two recursive calls.",
        "O(2^n)", "O(n)",
        "T(n) = T(n-1) + T(n-2) + O(1)"
    ),
    "Binary Search": (
        "Divide and Conquer",
        "Searches a sorted array by repeatedly reducing the search space.",
        "O(log n)", "O(log n)",
        "T(n) = T(n/2) + O(1)"
    ),
    "Merge Sort": (
        "Divide and Conquer",
        "Sorts an array by dividing it into smaller parts and merging them.",
        "O(n log n)", "O(n)",
        "T(n) = 2T(n/2) + O(n)"
    ),

    "Quick Sort": (
        "Divide and Conquer",
        "Sorts an array by selecting a pivot and recursively "
        "partitioning elements around it.",
        "O(n log n) Average",
        "O(n) Worst-case",
        "T(n) = T(k) + T(n-k-1) + O(n)"
    )
}

category, description, time_complexity, space_complexity, recurrence = descriptions[algorithm]

st.markdown(
    f'<div class="info-panel">'
    f'<b style="color:#a5b4fc">{category}</b>'
    f'<p style="color:#cbd5e1;margin-bottom:0">{description}</p>'
    f'</div>',
    unsafe_allow_html=True
)

st.write("")

# ---------------- INPUTS ----------------

st.markdown("### ⚙️ Algorithm Configuration")

if algorithm == "Factorial":
    n = st.number_input(
        "Enter number",
        min_value=0,
        max_value=12,
        value=5
    )

    run = st.button("▶ Execute Algorithm", use_container_width=True)

    if run:
        result, nodes, edges, trace = factorial_trace(int(n))

elif algorithm == "Fibonacci":
    n = st.number_input(
        "Enter Fibonacci position",
        min_value=0,
        max_value=10,
        value=6
    )

    run = st.button("▶ Execute Algorithm", use_container_width=True)

    if run:
        result, nodes, edges, trace = fibonacci_trace(int(n))

elif algorithm == "Binary Search":
    array_text = st.text_input(
        "Enter sorted array (comma separated)",
        "2,4,6,8,10,12,14,16,18"
    )

    target = st.number_input(
        "Enter target",
        value=14
    )

    run = st.button("▶ Execute Algorithm", use_container_width=True)

    if run:
        try:
            arr = [int(x.strip()) for x in array_text.split(",")]

            if not arr:
                raise ValueError

            if arr != sorted(arr):
                st.error("Please enter a sorted array.")
                st.stop()

            result, nodes, edges, trace = binary_search_trace(
                arr, int(target)
            )

        except ValueError:
            st.error("Enter valid comma-separated integers.")
            st.stop()

elif algorithm == "Merge Sort":
    array_text = st.text_input(
        "Enter array to sort (comma separated)",
        "38,27,43,3,9,82,10"
    )

    run = st.button("▶ Execute Algorithm", use_container_width=True)

    if run:
        try:
            arr = [int(x.strip()) for x in array_text.split(",")]

            if not arr:
                raise ValueError

            result, nodes, edges, trace = merge_sort_trace(arr)

        except ValueError:
            st.error("Enter valid comma-separated integers.")
            st.stop()
else:
    array_text = st.text_input(
        "Enter array to sort (comma separated)",
        "10,7,8,9,1,5"
    )

    run = st.button(
        "▶ Execute Algorithm",
        use_container_width=True
    )

    if run:
        try:
            arr = [
                int(x.strip())
                for x in array_text.split(",")
            ]

            if not arr:
                raise ValueError

            result, nodes, edges, trace = quick_sort_trace(arr)

        except ValueError:
            st.error("Enter valid comma-separated integers.")
            st.stop()

# ---------------- RESULTS ----------------

if run:
    st.divider()

    st.markdown("## 📊 Execution Overview")

    total_calls = len(nodes)
    max_depth = max(item["depth"] for item in trace)
    total_levels = max_depth + 1

    c1, c2, c3, c4 = st.columns(4)

    metrics = [
        ("TOTAL FUNCTION CALLS", total_calls),
        ("MAX RECURSION DEPTH", max_depth),
        ("TREE LEVELS", total_levels),
        ("TIME COMPLEXITY", time_complexity)
    ]

    for col, (label, value) in zip(
        [c1, c2, c3, c4], metrics
    ):
        col.markdown(
            f'<div class="metric-card">'
            f'<div class="metric-label">{label}</div>'
            f'<div class="metric-value">{value}</div>'
            f'</div>',
            unsafe_allow_html=True
        )

    st.write("")

    if algorithm == "Binary Search":
        if result == -1:
            st.error("Target element was not found.")
        else:
            st.success(f"Target found at index {result}.")

    elif algorithm in ["Merge Sort", "Quick Sort"]:
        st.success(f"Sorted array: {result}")

    else:
        st.success(f"Calculated result: {result}")

    # ---------------- TABS ----------------

    tab1, tab2, tab3, tab4 = st.tabs([
        "🌳 Recursion Tree",
        "📝 Execution Trace",
        "📐 Complexity Analysis",
        "📋 Call Details"
    ])

    # ---------------- TREE ----------------

    with tab1:
        st.markdown("### Recursive Call Visualization")

        dot = graphviz.Digraph()
        dot.attr(
            rankdir="TB",
            bgcolor="#0b1020",
            nodesep="0.35",
            ranksep="0.55"
        )

        dot.attr(
            "node",
            shape="box",
            style="rounded,filled",
            fillcolor="#1e3154",
            color="#818cf8",
            fontcolor="white",
            fontname="Arial",
            margin="0.18"
        )

        dot.attr(
            "edge",
            color="#818cf8",
            arrowsize="0.7"
        )

        for i, node in enumerate(nodes):
            dot.node(str(i), node)

        for parent, child in edges:
            dot.edge(str(parent), str(child))

        st.graphviz_chart(dot, use_container_width=True)

        st.caption(
            "Each node represents a recursive function call. "
            "Edges represent the relationship between calls."
        )

    # ---------------- TRACE ----------------

    with tab2:
        st.markdown("### Step-by-Step Execution")

        for i, item in enumerate(trace):
            st.markdown(
                f"""
                <div class="info-panel" style="margin-bottom:8px">
                    <span style="color:#818cf8;font-weight:bold">
                        STEP {i+1}
                    </span>
                    <br>
                    <span style="color:#e2e8f0">
                        {item['call']}
                    </span>
                    <br>
                    <span style="color:#94a3b8;font-size:13px">
                        Depth: {item['depth']} |
                        Returned: {item['result']}
                    </span>
                </div>
                """,
                unsafe_allow_html=True
            )

    # ---------------- COMPLEXITY ----------------

    with tab3:
        st.markdown("### Mathematical Analysis")

        st.markdown("**Recurrence Relation**")

        st.latex(recurrence)
        if algorithm == "Quick Sort":
            st.markdown(
                """
                **Case Analysis**

                - Best Case: O(n log n)
                - Average Case: O(n log n)
                - Worst Case: O(n²)
                - Average Auxiliary Space: O(log n)
                - Worst Auxiliary Space: O(n)
                """
            )
        st.markdown("**Asymptotic Complexity**")

        st.markdown(
            f"""
            - Time Complexity: **{time_complexity}**
            - Auxiliary Space Complexity: **{space_complexity}**
            - Total recursive calls: **{total_calls}**
            - Maximum recursion depth: **{max_depth}**
            """
        )

        if algorithm == "Factorial":
            st.info(
                "Each call generates only one further call. "
                "Therefore, the number of calls grows linearly."
            )

        elif algorithm == "Fibonacci":
            st.info(
                "Each non-base call generates two further calls. "
                "The same subproblems may be calculated repeatedly."
            )

        elif algorithm == "Binary Search":
            st.info(
                "Each call reduces the search interval approximately "
                "by half, resulting in logarithmic time complexity."
            )

        elif algorithm == "Merge Sort":
            st.info(
                "The array is divided into two equal halves "
                "and then merged. Each level requires linear work."
            )

        else:
            st.info(
                "Quick Sort partitions the array around a pivot "
                "and recursively sorts the resulting subarrays. "
                "Its average time complexity is O(n log n), "
                "but its worst-case time complexity is O(n²)."
            )

    # ---------------- CALL DETAILS ----------------

    with tab4:
        st.markdown("### Function Call Records")

        st.dataframe(
            [
                {
                    "Step": i + 1,
                    "Function Call": item["call"],
                    "Depth": item["depth"],
                    "Returned Value": str(item["result"])
                }
                for i, item in enumerate(trace)
            ],
            use_container_width=True,
            hide_index=True
        )

else:
    st.divider()
    st.info(
        "Select an algorithm, configure its input and click "
        "'Execute Algorithm' to explore its execution."
    )

st.divider()

st.caption(
    "Recursive Algorithm Trace & Recurrence Lab | "
    "Design and Analysis of Algorithms"
)