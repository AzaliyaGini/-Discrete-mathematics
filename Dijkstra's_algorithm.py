# Ввод матрицы весов
n = int(input("Введите количество вершин в графе: "))
ww = []
for i in range(n):
    row = list(map(int, input(f"Введите веса для вершины {i}: ").split()))
    ww.append(row)

# Установка начальной вершины
start_y = int(input("Введите начальную вершину: "))

# Создание списка для хранения стоимостей вершин
dd = [float('inf')] * n
dd[start_y] = 0

# Создание списка посещенных вершин
ff = [False] * n

# Поиск кратчайшего пути
for _ in range(n):
    # Выбор вершины с минимальной стоимостью из непосещенных вершин
    min_distance = float('inf')
    min_y = None
    for y in range(n):
        if not ff[y] and dd[y] < min_distance:
            min_distance = dd[y]
            min_y = y

    # Пометка вершины как посещенной
    ff[min_y] = True

    # Обновление стоимостей соседних вершин
    for neighbor in range(n):
        weight = ww[min_y][neighbor]
        if weight > 0:
            new_distance = dd[min_y] + weight
            if new_distance < dd[neighbor]:
                dd[neighbor] = new_distance

# Вывод кратчайших путей
for y in range(n):
    print(f"Кратчайший путь от вершины {start_y} до вершины {y}: {dd[y]}")
