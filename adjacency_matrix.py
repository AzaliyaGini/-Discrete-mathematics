# Ввод матрицы смежности
n = int(input("Введите размер матрицы: "))
mt = []
print("Введите матрицу смежности:")
for _ in range(n):
    row = list(map(int, input().split()))
    mt.append(row)
print(" ")

# Вывод матрицы смежности
print("Матрица смежности:")
for row in mt:
    print(*row)
print(" ")

# Вывод списков смежности
print("Списки смежности:")
sp = [[] for _ in range(n)]
for i in range(n):
    for j in range(n):
        if mt[i][j] == 1:
            sp[i].append(j)
for i, neighbors in enumerate(sp):
    print(f"Вершина {i}: {neighbors}")
print(" ")

# Вывод матрицы инцидентности
print("Матрица инцидентности:")
incidence_mt = [[0] * n for _ in range(n)]
for i in range(n):
    for j in range(n):
        if mt[i][j] == 1:
            incidence_mt[i][j] = 1
            incidence_mt[j][i] = 1
for row in incidence_mt:
    print(*row)
print(" ")
