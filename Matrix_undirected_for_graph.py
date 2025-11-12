mt = []

n = int(input("Введите размерность матрицы: "))

for i in range(n):
    row = list(map(int, input(f"Введите элементы {i + 1}-й строки через пробел: ").split()))
    mt.append(row)

while True:
    print("\nМеню:")
    print("1. Найти степень вершины")
    print("2. Найти вершины с заданной степенью")
    print("3. Найти количество четных вершин")
    print("4. Найти номера висячих вершин")
    print("5. Найти количество ребер в дополнении графа")
    print("6. Найти номера вершин смежных с заданной")
    print("7. Найти количество ребер в дополнении графа при удалении заданной вершины")
    print("0. Выход")

    choice = int(input("Введите номер команды: "))

    if choice == 0:
        break

    elif choice == 1:
        vertex = int(input("Введите номер вершины: "))
        degree = sum(mt[vertex - 1])
        print("Степень вершины:", degree)

    elif choice == 2:
        degree_to_find = int(input("Введите степень вершины: "))
        vv_with_degree = [i + 1 for i, row in enumerate(mt) if sum(row) == degree_to_find]
        print("Вершины с заданной степенью:", vv_with_degree)

    elif choice == 3:
        even_vv = sum(sum(row) % 2 == 0 for row in mt)
        print("Количество четных вершин:", even_vv)

    elif choice == 4:
        pendant_vv = [i + 1 for i, row in enumerate(mt) if sum(row) == 1]
        print("Номера висячих вершин:", pendant_vv)

    elif choice == 5:
        complement_edges = (n * (n - 1)) // 2 - sum(sum(row) for row in mt) // 2
        print("Количество ребер в дополнении графа:", complement_edges)

    elif choice == 6:
        vertex = int(input("Введите номер вершины: "))
        adjacent_vv = [i + 1 for i, val in enumerate(mt[vertex - 1]) if val == 1]
        print("Номера вершин смежных с заданной:", adjacent_vv)

    elif choice == 7:
        vertex = int(input("Введите номер вершины: "))
        complement_edges_without_vertex = complement_edges - sum(mt[vertex - 1])
        print("Количество ребер в дополнении графа при удалении заданной вершины:", complement_edges_without_vertex)

    else:
        print("Некорректный номер команды. Попробуйте еще раз.")

