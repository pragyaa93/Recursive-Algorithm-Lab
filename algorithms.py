
def factorial_trace(n):
    nodes, edges, trace = [], [], []

    def solve(k, depth=0, parent=None):
        node_id = len(nodes)
        nodes.append(f"factorial({k})")

        if parent is not None:
            edges.append((parent, node_id))

        trace_index = len(trace)
        trace.append({
            "call": f"factorial({k})",
            "depth": depth,
            "result": None
        })

        if k <= 1:
            result = 1
        else:
            result = k * solve(k - 1, depth + 1, node_id)

        trace[trace_index]["result"] = result
        return result

    result = solve(n)

    return result, nodes, edges, trace


def fibonacci_trace(n):
    nodes, edges, trace = [], [], []

    def solve(k, depth=0, parent=None):
        node_id = len(nodes)
        nodes.append(f"fib({k})")

        if parent is not None:
            edges.append((parent, node_id))

        trace_index = len(trace)
        trace.append({
            "call": f"fib({k})",
            "depth": depth,
            "result": None
        })

        if k <= 1:
            result = k
        else:
            left = solve(k - 1, depth + 1, node_id)
            right = solve(k - 2, depth + 1, node_id)
            result = left + right

        trace[trace_index]["result"] = result
        return result

    result = solve(n)

    return result, nodes, edges, trace


def binary_search_trace(arr, target):
    nodes, edges, trace = [], [], []

    def solve(low, high, depth=0, parent=None):
        if low <= high:
            mid = (low + high) // 2
            label = f"Search({low},{high})\\nmid={mid}, value={arr[mid]}"
        else:
            mid = None
            label = f"Search({low},{high})\\nNot found"

        node_id = len(nodes)
        nodes.append(label)

        if parent is not None:
            edges.append((parent, node_id))

        trace_index = len(trace)
        trace.append({
            "call": label.replace("\\n", " | "),
            "depth": depth,
            "result": None
        })

        if low > high:
            result = -1
        elif arr[mid] == target:
            result = mid
        elif arr[mid] < target:
            result = solve(mid + 1, high, depth + 1, node_id)
        else:
            result = solve(low, mid - 1, depth + 1, node_id)

        trace[trace_index]["result"] = result
        return result

    result = solve(0, len(arr) - 1)

    return result, nodes, edges, trace


def merge_sort_trace(arr):
    nodes, edges, trace = [], [], []

    def solve(items, depth=0, parent=None):
        node_id = len(nodes)
        nodes.append(f"Sort {items}")

        if parent is not None:
            edges.append((parent, node_id))

        trace_index = len(trace)
        trace.append({
            "call": f"merge_sort({items})",
            "depth": depth,
            "result": None
        })

        if len(items) <= 1:
            result = items[:]
        else:
            mid = len(items) // 2

            left = solve(items[:mid], depth + 1, node_id)
            right = solve(items[mid:], depth + 1, node_id)

            result = []
            i = j = 0

            while i < len(left) and j < len(right):
                if left[i] <= right[j]:
                    result.append(left[i])
                    i += 1
                else:
                    result.append(right[j])
                    j += 1

            result.extend(left[i:])
            result.extend(right[j:])

        trace[trace_index]["result"] = result
        return result

    result = solve(arr)

    return result, nodes, edges, trace


def quick_sort_trace(arr):
    nodes, edges, trace = [], [], []

    def solve(items, depth=0, parent=None):
        node_id = len(nodes)

        if len(items) <= 1:
            label = f"QuickSort({items})"
        else:
            label = f"QuickSort({items})\\nPivot={items[-1]}"

        nodes.append(label)

        if parent is not None:
            edges.append((parent, node_id))

        trace_index = len(trace)

        trace.append({
            "call": label.replace("\\n", " | "),
            "depth": depth,
            "result": None
        })

        if len(items) <= 1:
            result = items[:]

        else:
            pivot = items[-1]

            left = [x for x in items[:-1] if x <= pivot]
            right = [x for x in items[:-1] if x > pivot]

            sorted_left = solve(left, depth + 1, node_id)
            sorted_right = solve(right, depth + 1, node_id)

            result = sorted_left + [pivot] + sorted_right

        trace[trace_index]["result"] = result

        return result

    result = solve(arr)

    return result, nodes, edges, trace
