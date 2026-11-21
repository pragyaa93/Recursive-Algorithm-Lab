import streamlit as st
import time
import random
import statistics
import pandas as pd

# ---------------- ALGORITHMS ----------------

def recursive_factorial(n):
    if n <= 1:
        return 1
    return n * recursive_factorial(n - 1)


def iterative_factorial(n):
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def recursive_fibonacci(n):
    if n <= 1:
        return n
    return recursive_fibonacci(n - 1) + recursive_fibonacci(n - 2)


def iterative_fibonacci(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2

    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    return result + left[i:] + right[j:]


def quick_sort(arr):
    if len(arr) <= 1:
        return arr

    pivot = arr[len(arr) // 2]

    left = [x for x in arr if x < pivot]
    equal = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]

    return quick_sort(left) + equal + quick_sort(right)


# ---------------- BENCHMARK FUNCTION ----------------

def measure_time(function, *args, repeats=3):
    timings = []

    for _ in range(repeats):
        start = time.perf_counter()
        function(*args)
        end = time.perf_counter()

        timings.append((end - start) * 1000)

    return statistics.median(timings)


# ---------------- PERFORMANCE PAGE ----------------

def render_performance():

    st.title("⚡ Performance Comparison Lab")

    st.write(
        "Compare recursive and iterative algorithms, "
        "study execution time and understand algorithm efficiency."
    )

    st.divider()

    st.sidebar.subheader("Benchmark Settings")

    comparison = st.selectbox(
        "Choose comparison",
        [
            "Factorial: Recursive vs Iterative",
            "Fibonacci: Recursive vs Iterative",
            "Merge Sort vs Quick Sort"
        ]
    )

    repeats = st.slider(
        "Number of test repetitions",
        min_value=3,
        max_value=7,
        value=3
    )

    st.info(
        "Execution times are measured in milliseconds. "
        "Results may vary depending on your computer."
    )

    if st.button("▶ Run Performance Analysis",
                 use_container_width=True):

        data = []

        with st.spinner("Running benchmarks..."):

            # FACTORIAL
            if comparison == "Factorial: Recursive vs Iterative":

                sizes = [50, 100, 200, 400, 800]

                for n in sizes:
                    recursive_time = measure_time(
                        recursive_factorial, n, repeats=repeats
                    )

                    iterative_time = measure_time(
                        iterative_factorial, n, repeats=repeats
                    )

                    data.extend([
                        {
                            "Input Size": n,
                            "Algorithm": "Recursive",
                            "Time (ms)": recursive_time
                        },
                        {
                            "Input Size": n,
                            "Algorithm": "Iterative",
                            "Time (ms)": iterative_time
                        }
                    ])

                theoretical = "Both: O(n) time"

            # FIBONACCI
            elif comparison == "Fibonacci: Recursive vs Iterative":

                sizes = [10, 15, 20, 25, 30]

                for n in sizes:
                    recursive_time = measure_time(
                        recursive_fibonacci, n, repeats=repeats
                    )

                    iterative_time = measure_time(
                        iterative_fibonacci, n, repeats=repeats
                    )

                    data.extend([
                        {
                            "Input Size": n,
                            "Algorithm": "Recursive",
                            "Time (ms)": recursive_time
                        },
                        {
                            "Input Size": n,
                            "Algorithm": "Iterative",
                            "Time (ms)": iterative_time
                        }
                    ])

                theoretical = (
                    "Recursive: O(2^n) | Iterative: O(n)"
                )

            # SORTING
            else:

                sizes = [100, 500, 1000, 2000, 4000]

                for n in sizes:

                    random.seed(42 + n)
                    arr = [
                        random.randint(0, 100000)
                        for _ in range(n)
                    ]

                    merge_time = measure_time(
                        merge_sort, arr, repeats=repeats
                    )

                    quick_time = measure_time(
                        quick_sort, arr, repeats=repeats
                    )

                    data.extend([
                        {
                            "Input Size": n,
                            "Algorithm": "Merge Sort",
                            "Time (ms)": merge_time
                        },
                        {
                            "Input Size": n,
                            "Algorithm": "Quick Sort",
                            "Time (ms)": quick_time
                        }
                    ])

                theoretical = (
                    "Merge Sort: O(n log n) | "
                    "Quick Sort: O(n log n) average"
                )

        df = pd.DataFrame(data)

        st.session_state["benchmark_data"] = df
        st.session_state["benchmark_theory"] = theoretical

    # ---------------- DISPLAY RESULTS ----------------

    if "benchmark_data" in st.session_state:

        df = st.session_state["benchmark_data"]
        theoretical = st.session_state["benchmark_theory"]

        st.divider()
        st.subheader("📊 Benchmark Results")

        pivot = df.pivot(
            index="Input Size",
            columns="Algorithm",
            values="Time (ms)"
        )

        st.line_chart(pivot, y_label="Time (ms)")

        st.subheader("📋 Detailed Results")

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

        st.subheader("📐 Theoretical Complexity")

        st.success(theoretical)

        st.subheader("💡 Performance Insights")

        averages = df.groupby("Algorithm")["Time (ms)"].mean()

        for name, value in averages.items():
            st.write(f"**{name}:** {value:.5f} ms average")

        st.caption(
            "Benchmark measurements are experimental, not "
            "proofs of asymptotic complexity. Small inputs and "
            "system load can affect observed timings."
        )

        csv = df.to_csv(index=False)

        st.download_button(
            "⬇ Download Benchmark Results (CSV)",
            csv,
            file_name="performance_results.csv",
            mime="text/csv"
        )
