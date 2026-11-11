
def factorial_trace(n):
    nodes = []
    edges = []
    trace = []

    def factorial(k, depth=0, parent=None):
        node_id = len(nodes)
        nodes.append(f"factorial({k})")

        trace.append("  " * depth + f"factorial({k})")

        if parent is not None:
            edges.append((parent, node_id))

        if k <= 1:
            return 1

        return k * factorial(k - 1, depth + 1, node_id)

    result = factorial(n)
    return result, nodes, edges, trace

def fibonacci_trace(n):
    nodes = []
    edges = []
    trace = []

    def fibonacci(k, depth=0, parent=None):
        node_id = len(nodes)
        nodes.append(f"fib({k})")

        trace.append("  " * depth + f"fib({k})")

        if parent is not None:
            edges.append((parent, node_id))

        if k <= 1:
            return k

        left = fibonacci(k - 1, depth + 1, node_id)
        right = fibonacci(k - 2, depth + 1, node_id)

        return left + right

    result = fibonacci(n)
    return result, nodes, edges, trace