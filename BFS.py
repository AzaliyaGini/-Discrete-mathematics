n = int(input("Введите количество вершин: "))

mt = []
for i in range(n):
    row = list(map(int, input(f"Введите строку матрицы смежности для вершины {i}: ").split()))
    mt.append(row)

visited = [False] * n
ff = []

start = int(input("Введите начальную вершину: "))

ff.append(start)
visited[start] = True

while ff:
    a = ff.pop(0)
    print(a)

    for i in range(n):
        if mt[a][i] != 0 and not visited[i]:
            ff.append(i)
            visited[i] = True








