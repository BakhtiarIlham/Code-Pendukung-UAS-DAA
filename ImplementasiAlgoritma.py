import heapq
import time

graph = {
    'S': {'A': 4, 'B': 10},
    'A': {'B': 5, 'C': 12},
    'B': {'C': 3, 'D': 11},
    'C': {'D': 2, 'E': 7},
    'D': {'E': 6},
    'E': {}
}

def dijkstra(graph, start):
    distances = {node: float('infinity') for node in graph}
    distances[start] = 0

    pq = [(0, start)]
    predecessors = {node: None for node in graph}

    while pq:
        current_distance, current_node = heapq.heappop(pq)

        if current_distance > distances[current_node]:
            continue

        for neighbor, weight in graph[current_node].items():
            distance = current_distance + weight

            if distance < distances[neighbor]:
                distances[neighbor] = distance
                predecessors[neighbor] = current_node
                heapq.heappush(pq, (distance, neighbor))

    return distances, predecessors

start_time = time.time()
jarak, jalur = dijkstra(graph, 'S')
end_time = time.time()

print(f"Jarak Terpendek dari S: {jarak}")
print(f"Waktu Eksekusi: {(end_time - start_time) * 1000:.4f} ms")
