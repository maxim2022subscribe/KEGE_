from itertools import permutations as perm

graph = "BH BA HA HF AE EG EC GC FG FD DC".split()
matrix = "33 233 233 332 332 333 333 33".split()

for line in *perm(sorted("BHAEGFCD")):
    if all(str(line.index(i)+1) in matrix[line.index(j)] for i,j in graph):
        print(*line)