import numpy as np

hours = np.arange(0, 22, 3)
line = np.linspace(0, 1, 5)
zeros = np.zeros(6, dtype=int)
unknown_table = np.full((2, 3), -1)
identity = np.eye(3, dtype=int)

print("hours:", hours)
print("shape:", hours.shape)
print("ndim:", hours.ndim)
print("size:", hours.size)
print("dtype:", hours.dtype)
print("Третий элемент:", hours[2])
print("Последний элемент:", hours[-1])
print("Индексы 2–5:", hours[2:6])
print("Каждый второй:", hours[::2])
print("В обратном порядке:", hours[::-1])

temperatures = np.array([
    [12, 14, 13, 15],
    [11, 13, 16, 17],
    [10, 12, 15, 18],
])

print("temperatures shape:", temperatures.shape)
print("ndim:", temperatures.ndim)
print("size:", temperatures.size)
print("Вторая строка, третий столбец:", temperatures[1, 2])
print("Первая строка:", temperatures[0])
print("Последний столбец:", temperatures[:, -1])
print("Первые две строки без первого столбца:", temperatures[:2, 1:])
center = temperatures[:2, 1:3]
print("Центральный фрагмент:", center)
print("shape:", center.shape)

matrix = np.arange(1, 26).reshape(5, 5)
first_rows = matrix[:3, :]
last_rows = matrix[-2:, :]
first_columns = matrix[:, :2]
fragment = matrix[1:4, 2:5]
corner = matrix[-2:, -2:]

print("Первые три строки:", first_rows)
print("shape:", first_rows.shape)
print("Последние две строки:", last_rows)
print("shape:", last_rows.shape)
print("Первые два столбца:", first_columns)
print("shape:", first_columns.shape)
print("Строки 1–3, столбцы 2–4:", fragment)
print("shape:", fragment.shape)
print("Правый нижний угол:", corner)
print("shape:", corner.shape)

vector = np.array([10, 20, 30, 40, 50])
vector[1:4] = 0
print("vector:", vector)

small_matrix = np.arange(1, 10).reshape(3, 3)
small_matrix[0, :] = -1
small_matrix[1:, 1:] = 9
print("small_matrix:", small_matrix)

# copy() создаёт отдельный массив, чтобы изменения не затронули hours.
changed_hours = hours.copy()
changed_hours[2:5] = 99
changed_hours[::2] = -1
print("changed_hours:", changed_hours)
print("Исходный hours:", hours)

changed_matrix = matrix.copy()
changed_matrix[1, :] = 0
changed_matrix[:, -1] = -1
changed_matrix[1:4, 1:4] = 100
print("changed_matrix:", changed_matrix)
print("Исходная matrix:", matrix)

numbers = np.arange(12)
# 3 * 4 = 12, поэтому форма подходит. Для (5, 3) нужно 15 элементов.
table = numbers.reshape(3, 4)
transposed = table.T
print("numbers shape:", numbers.shape)
print("table shape:", table.shape)
print("transposed shape:", transposed.shape)
