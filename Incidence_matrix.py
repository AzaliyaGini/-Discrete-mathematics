def find_edges_incident_to_vertex(incident_matrix, vertex):
    edges = []
    for i in range(len(incident_matrix[0])):
        incident_count = 0
        incident_edge = -1
        for j in range(len(incident_matrix)):
            if incident_matrix[j][i] != 0:
                incident_count += 1
                incident_edge = j
        if incident_count == 2 and incident_edge == vertex:
            edges.append(i)
    return edges

def find_vertices_with_degree(incident_matrix, degree):
    vertices = []
    for i in range(len(incident_matrix)):
        vertex_degree = 0
        for j in range(len(incident_matrix[0])):
            if incident_matrix[i][j] != 0:
                vertex_degree += 1
        if vertex_degree == degree:
            vertices.append(i)
    return vertices

def find_pendant_vertices(incident_matrix):
    pendant_vertices = []
    for i in range(len(incident_matrix)):
        vertex_degree = 0
        for j in range(len(incident_matrix[0])):
            if incident_matrix[i][j] != 0:
                vertex_degree += 1
        if vertex_degree == 1:
            pendant_vertices.append(i)
    return pendant_vertices

def find_even_vertices(incident_matrix):
    even_vertices = []
    for i in range(len(incident_matrix)):
        vertex_degree = 0
        for j in range(len(incident_matrix[0])):
            if incident_matrix[i][j] != 0:
                vertex_degree += 1
        if vertex_degree % 2 == 0:
            even_vertices.append(i)
    return even_vertices

def find_edges_in_complement_graph(incident_matrix):
    complement_edges = []
    for i in range(len(incident_matrix[0])):
        edge_count = 0
        for j in range(len(incident_matrix)):
            if incident_matrix[j][i] != 0:
                edge_count += 1
        if edge_count == 1:
            complement_edges.append(i)
    return len(complement_edges)

def find_edges_incident_to_vertex_in_complement_graph(incident_matrix, vertex):
    complement_edges = find_edges_in_complement_graph(incident_matrix)
    edges = find_edges_incident_to_vertex(incident_matrix, vertex)
    return len(edges), complement_edges - len(edges)

n, m = map(int, input("Введите количество вершин и рёбер через пробел: ").split())
incident_matrix = []
print("Введите матрицу инцидентности построчно:")
for _ in range(n):
    row = list(map(int, input().split()))
    incident_matrix.append(row)

while True:
    print("\nМеню:")
    print("а) Найти количество рёбер, инцидентных вводимой вершине")
    print("б) Найти вершины с вводимой степенью")
    print("в) Найти висячие вершины")
    print("г) Найти номера чётных вершин")
    print("д) Найти количество рёбер в дополнении графа")
    print("е) Найти количество рёбер, инцидентных вводимой вершине в дополнении графа")

    choice = input("Выберите пункт меню (а, б, в, г, д, е): ")

    if choice == "а":
        vertex = int(input("Введите номер вершины: "))
        edges_incident_to_vertex = find_edges_incident_to_vertex(incident_matrix, vertex)
        print("Рёбра, инцидентные вершине", vertex, ":", edges_incident_to_vertex)
    elif choice == "б":
        degree = int(input("Введите степень вершины: "))
        vertices_with_degree = find_vertices_with_degree(incident_matrix, degree)
        print("Вершины со степенью", degree, ":", vertices_with_degree)
    elif choice == "в":
        pendant_vertices = find_pendant_vertices(incident_matrix)
        print("Висячие вершины:", pendant_vertices)
    elif choice == "г":
        even_vertices = find_even_vertices(incident_matrix)
        print("Чётные вершины:", even_vertices)
    elif choice == "д":
        complement_edges_count = find_edges_in_complement_graph(incident_matrix)
        print("Количество рёбер в дополнении графа:", complement_edges_count)
    elif choice == "е":
        vertex = int(input("Введите номер вершины: "))
        edges_in_complement_graph = find_edges_incident_to_vertex_in_complement_graph(incident_matrix, vertex)
        print("Количество рёбер, инцидентных вершине", vertex, "в дополнении графа:", edges_in_complement_graph)
    else:
        print("Неверный пункт меню. Попробуйте снова.")
        continue

    continue_execution = input("Желаете продолжить? (да/нет): ")
    if continue_execution.lower() != 'да':
        break

