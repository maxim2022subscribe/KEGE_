from itertools import permutations as perm

graph = "АБ БЕ ЕД ДГ ГЖ ЖВ ВБ ЖБ ЖЕ ЖД".split()
matrix = "47 46 6 12567 467 2345 145".split()

for line in perm("АБВГДЕЖ"):
    if all(str(line.index(i)+1) in matrix[line.index(j)] for j,i in graph):
        print(*line)


