import heapq

metro = {
    'Sadat': [('Opera', 2), ('Shohadaa', 4), ('Nasser', 2)],
    'Opera': [('Sadat', 2), ('Dokki', 3)],
    'Dokki': [('Opera', 3), ('Bohooth', 2)],
    'Bohooth': [('Dokki', 2), ('Cairo University', 3)],
    'Nasser': [('Sadat', 2), ('Orabi', 2), ('Attaba', 3)],
    'Orabi': [('Nasser', 2), ('Shohadaa', 2)],
    'Shohadaa': [('Sadat', 4), ('Orabi', 2), ('Attaba', 2)],
    'Attaba': [('Nasser', 3), ('Shohadaa', 2)],
    'Cairo University': [('Bohooth', 3)]
}

def dijkstra(graph, start, target):
    d = {station: float('inf') for station in graph}
    d[start] = 0
    previous = {station: None for station in graph}
    pq = [(0, start)]

    while pq:
        current_dist, u = heapq.heappop(pq)

        if current_dist > d[u]:
            continue

        if u == target:
            break

        for v, weight in graph[u]:
            if d[u] + weight < d[v]:
                d[v] = d[u] + weight
                previous[v] = u
                heapq.heappush(pq, (d[v], v))

    path = []
    curr = target
    while curr is not None:
        path.append(curr)
        curr = previous[curr]
    path.reverse()

    return d[target], path

time, route = dijkstra(metro, 'Shohadaa', 'Cairo University')
print("Best Route:", " -> ".join(route))
print("Total Time:", time, "mins")
