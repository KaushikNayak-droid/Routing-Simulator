import streamlit as st
import networkx as nx
import matplotlib.pyplot as plt
import heapq
import time

st.set_page_config(page_title="Routing Simulator", layout="wide")

st.title("🌐 Computer Network Routing Simulator")

# -------------------------------
# User Input
# -------------------------------
num_nodes = st.number_input("Enter number of nodes", min_value=2, max_value=20, value=3)

edges_input = st.text_area(
    "Enter edges (format: u v weight, one per line)",
    "0 1 2\n1 2 1\n0 2 5"
)

start_node = st.number_input("Enter source node", min_value=0, max_value=num_nodes-1, value=0)

# -------------------------------
# Parse Input
# -------------------------------
edges = []
graph = {i: [] for i in range(num_nodes)}

for line in edges_input.split("\n"):
    try:
        u, v, w = map(int, line.split())
        edges.append((u, v, w))
        graph[u].append((v, w))
        graph[v].append((u, w))  # undirected
    except:
        continue

# -------------------------------
# Dijkstra Algorithm
# -------------------------------
def dijkstra(graph, start):
    dist = {node: float('inf') for node in graph}
    dist[start] = 0
    pq = [(0, start)]

    while pq:
        current_dist, u = heapq.heappop(pq)

        for v, weight in graph[u]:
            if dist[v] > current_dist + weight:
                dist[v] = current_dist + weight
                heapq.heappush(pq, (dist[v], v))

    return dist

# -------------------------------
# Bellman-Ford Algorithm
# -------------------------------
def bellman_ford(edges, V, start):
    dist = [float('inf')] * V
    dist[start] = 0

    for _ in range(V - 1):
        for u, v, w in edges:
            if dist[u] != float('inf') and dist[u] + w < dist[v]:
                dist[v] = dist[u] + w

    return dist

# -------------------------------
# Run Simulation
# -------------------------------
if st.button("Run Simulation"):

    col1, col2 = st.columns(2)

    # Dijkstra
    start_time = time.time()
    dijkstra_result = dijkstra(graph, start_node)
    dijkstra_time = time.time() - start_time

    # Bellman-Ford
    start_time = time.time()
    bellman_result = bellman_ford(edges, num_nodes, start_node)
    bellman_time = time.time() - start_time

    # -------------------------------
    # Results
    # -------------------------------
    col1.subheader("📌 Dijkstra Result")
    col1.write(dijkstra_result)
    col1.write(f"Time: {dijkstra_time:.6f} sec")

    col2.subheader("📌 Bellman-Ford Result")
    col2.write(bellman_result)
    col2.write(f"Time: {bellman_time:.6f} sec")

    # -------------------------------
    # Graph Visualization
    # -------------------------------
    st.subheader("📊 Network Graph")

    G = nx.Graph()
    G.add_weighted_edges_from(edges)

    pos = nx.spring_layout(G)

    plt.figure()
    nx.draw(G, pos, with_labels=True)
    labels = nx.get_edge_attributes(G, 'weight')
    nx.draw_networkx_edge_labels(G, pos, edge_labels=labels)

    st.pyplot(plt)

    # -------------------------------
    # Performance Comparison
    # -------------------------------
    st.subheader("📈 Time Comparison")

    labels = ["Dijkstra", "Bellman-Ford"]
    times = [dijkstra_time, bellman_time]

    plt.figure()
    plt.bar(labels, times)
    plt.ylabel("Execution Time (sec)")
    plt.title("Algorithm Comparison")

    st.pyplot(plt)