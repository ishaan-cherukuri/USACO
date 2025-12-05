def revegetate(N, M, edges):
    # Adjacency list to represent the graph
    adj = [[] for _ in range(N + 1)]
    
    # Fill adjacency list based on edges
    for a, b in edges:
        adj[a].append(b)
        adj[b].append(a)
    
    # Array to store the grass type for each pasture, initialized to 0 (unassigned)
    grass_types = [0] * (N + 1)
    
    # Function to find the smallest valid grass type for a given pasture
    def find_smallest_valid_grass(pasture):
        # Check which grass types are already used by neighbors
        used_grass = [False] * 5  # grass types 1 to 4
        for neighbor in adj[pasture]:
            if grass_types[neighbor] > 0:
                used_grass[grass_types[neighbor]] = True
        
        # Find the smallest unused grass type
        for grass_type in range(1, 5):
            if not used_grass[grass_type]:
                return grass_type
    
    # Assign grass types to each pasture
    for pasture in range(1, N + 1):
        # If this pasture has not been assigned a grass type, assign the smallest valid one
        if grass_types[pasture] == 0:
            grass_types[pasture] = find_smallest_valid_grass(pasture)
    
    # Convert grass_types list to the desired output format (ignoring index 0)
    result = ''.join(map(str, grass_types[1:]))
    return result

n, m = [int(token) for token in input().split()]
edges = []

for i in range(n):
    edges.append(tuple([int(token) for token in input().split()]))

result = revegetate(n, m, edges)
print(result)
