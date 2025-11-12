def extremal_path(graph, start, end, min_max):
    V = len(graph)
    d = [float('inf')] * V
    d[start] = 0
    parent = [-1] * V

    for _ in range(V - 1):
        for u in range(V):
            for v in range(V):
                if graph[u][v] != 0:
                    if min_max == "min":
                        if d[u] + graph[u][v] < d[v]:
                            d[v] = d[u] + graph[u][v]
                            parent[v] = u
                    elif min_max == "max":
                        if d[u] + graph[u][v] > d[v]:
                            d[v] = d[u] + graph[u][v]
                            parent[v] = u

    path = []
    node = end
    while node != -1:
        path.insert(0, node)
        node = parent[node]

    return path

def print_path(path):
    print("Экстремальный путь:")
    for node in path:
        print(node, end=" ")
    print()

def main():
    n = int(input("Введите количество узлов: "))
    graph = []
    print("Введите матрицу смежности:")
    for _ in range(n):
        row = list(map(int, input().split()))
        graph.append(row)

    start_node = int(input("Введите начальный узел: "))
    end_node = int(input("Введите конечный узел: "))

    extremal_type = input("Выберите тип экстремума (min/max): ")

    path = extremal_path(graph, start_node, end_node, extremal_type)
    print_path(path)

if __name__ == "__main__":
    main()
