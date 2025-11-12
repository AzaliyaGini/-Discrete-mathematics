def find_eulerian_path(adjacency_matrix):
    def find_next_edge(v):
        for i in range(len(adjacency_matrix)):
            if adjacency_matrix[v][i]:
                return i
        return -1

    num_edges = sum(sum(row) for row in adjacency_matrix) // 2

    if num_edges == 0:
        return []

    circuit = []
    stack = [0]
    while stack:
        v = stack[-1]
        u = find_next_edge(v)
        if u == -1:
            circuit.append(v)
            stack.pop()
        else:
            stack.append(u)
            adjacency_matrix[v][u] = 0
            adjacency_matrix[u][v] = 0

    euler_path = []
    for i in range(len(circuit) - 1, 0, -1):
        euler_path.append((circuit[i], circuit[i - 1]))
    return euler_path

# Ввод матрицы смежности
n = int(input("Введите количество вершин в графе: "))
adj_matrix = []
print("Введите матрицу смежности (по строке через пробел для каждой вершины):")
for _ in range(n):
    row = list(map(int, input().split()))
    adj_matrix.append(row)

# Найдем Эйлеров путь
euler_path = find_eulerian_path(adj_matrix)

# Вывод результата
print("Эйлеров путь:")
for edge in euler_path:
    print(f"{edge[0]} -> {edge[1]}")
