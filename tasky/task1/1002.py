from itertools import permutations as perm

graph = "АБ АВ БВ БГ ГД ДВ ГЕ ДЗ ЗЕ".split()
matrix = "33 233 233 233 233 23 23".split()

for line in perm("АБВГДЗЕ"):
    if all(line,index(i) + 1 in matrix.index[line.index(j)] for i,j in graph):
        print(*line)