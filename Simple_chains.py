n = int(input("Введите количество вершин: "))

mt = []
for i in range(n):
    row = list(map(int, input(f"Введите строку матрицы смежности для вершины {i}: ").split()))
    mt.append(row)

visited = [False] * n
stack = []

gr = []

for start_ff in range(n):
    if not visited[start_ff]:
        group = []
        stack.append(start_ff)
        visited[start_ff] = True

        while stack:
            ff = stack.pop()

            group.append(ff)

            for i in range(n - 1, -1, -1):
                if mt[ff][i] != 0 and not visited[i]:
                    stack.append(i)
                    visited[i] = True

        gr.append(group)

print("Группы цепей:")
for group in gr:
    print(group)



