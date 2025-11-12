n = int(input("Введите количество вершин: "))

mt = []
for i in range(n):
    row = list(map(int, input(f"Введите строку матрицы смежности для вершины {i}: ").split()))
    mt.append(row)

k = []
for i in range(n):
    for j in range(i + 1, n):
        if mt[i][j] != 0:
            k.append((i, j, mt[i][j]))

k.sort(key=lambda x: x[2])

tree = []
ff = []
for i in range(n):
    ff.append(i)

total_weight = 0

for edge in k:
    u, v, weight = edge
    if ff[u] != ff[v]:
        tree.append((u, v))
        total_weight += weight
        old_ff = ff[v]
        new_ff = ff[u]
        for i in range(n):
            if ff[i] == old_ff:
                ff[i] = new_ff

print("Кратчайший остов:")
for edge in tree:
    print(edge[0], "-", edge[1])

print("Длина кратчайшего остова:", total_weight)
