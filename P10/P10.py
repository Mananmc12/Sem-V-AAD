import heapq

def dijkstra(graph, start):
    pq = [(0, start)]
    distances = {node: float('inf') for node in graph}
    distances[start] = 0
    while pq:
        current_distance, current_node = heapq.heappop(pq)
        if current_distance > distances[current_node]:
            continue
        for neighbor, weight in graph[current_node].items():
            distance = current_distance + weight
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                heapq.heappush(pq, (distance, neighbor))
    return distances

n = int(input("Enter total number of nodes: "))
nodes = input("Enter node names (like A B C D E): ").split()
graph = {node: {} for node in nodes}
edges = int(input("Enter number of edges: "))

print("Enter edges in format: <From> <To> <Cost>")
for _ in range(edges):
    u, v, w = input().split()
    w = int(w)
    graph[u][v] = w

start = input("Enter the node from where you want to calculate the distance: ").strip().upper()
distances = dijkstra(graph, start)

print("\nSource\tDestination\tCost")
for node in nodes:
    print(f"{start}\t{node}\t\t{distances[node] if distances[node] != float('inf') else '∞'}")
