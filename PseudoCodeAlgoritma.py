import heapq

def dijkstra(graph, source):
    # Inisialisasi jarak dan predecessor
    dist = {v: float('inf') for v in graph}
    prev = {v: None for v in graph}

    dist[source] = 0

    # Q direpresentasikan sebagai priority queue
    Q = [(0, source)]

    while Q:
        current_dist, u = heapq.heappop(Q)

        # Lewati jika jarak bukan yang terbaru
        if current_dist > dist[u]:
            continue

        # Iterasi semua tetangga u
        for v, weight in graph[u].items():
            alt = dist[u] + weight
            if alt < dist[v]:
                dist[v] = alt
                prev[v] = u
                heapq.heappush(Q, (alt, v))

    return dist, prev