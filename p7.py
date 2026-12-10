buildings = ['A', 'B', 'C', 'D', 'E', 'F']
edges = [
    ('A', 'B', 4),
    ('A', 'C', 3),
    ('B', 'C', 2),
    ('B', 'D', 7),
    ('C', 'D', 5),
    ('C', 'E', 8),
    ('D', 'E', 2),
    ('D', 'F', 6),
    ('E', 'F', 3)
]

parent = {b: b for b in buildings}

def find(x):
    while parent[x] != x:
        x = parent[x]
    return x

def union(x, y):
    root_x = find(x)
    root_y = find(y)
    if root_x != root_y:
        parent[root_x] = root_y

edges.sort(key=lambda item: item[2])

mst = []
total_cost = 0

for u, v, w in edges:
    if find(u) != find(v):
        union(u, v)
        mst.append((u, v, w))
        total_cost += w
        if len(mst) == len(buildings) - 1:
            break

print("Selected Cables:")
for u, v, w in mst:
    print(f"{u} - {v} (cost {w})")
print("Total Cost:", total_cost)
