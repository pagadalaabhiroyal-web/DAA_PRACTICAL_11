
# Floyd-Warshall Algorithm

INF = 99999

# Number of vertices
V = 4

# Adjacency Matrix
graph = [
    [0,   5,   INF, 10],
    [INF, 0,   3,   INF],
    [INF, INF, 0,   1],
    [INF, INF, INF, 0]
]

# Floyd-Warshall Algorithm
dist = [row[:] for row in graph]

for k in range(V):
    for i in range(V):
        for j in range(V):
            dist[i][j] = min(
                dist[i][j],
                dist[i][k] + dist[k][j]
            )

# Print shortest distance matrix
print("Shortest Distance Matrix:")

for i in range(V):
    for j in range(V):
        if dist[i][j] == INF:
            print("INF", end=" ")
        else:
            print(dist[i][j], end=" ")
    print()
