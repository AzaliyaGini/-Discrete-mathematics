mt = []

n = int(input("Введите размерность матрицы: "))

for i in range(n):
    row = list(map(int, input(f"Введите элементы {i+1}-й строки через пробел: ").split()))
    mt.append(row)

v = len(mt)
w = sum(sum(row) for row in mt) // 2

print("Количество вершин:", v)
print("Количество ребер:", w)
