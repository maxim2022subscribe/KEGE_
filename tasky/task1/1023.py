from itertools import permutations as perm

graph = "EH HG GC CF FA FD DE DB BH BG".split()
matrix = "333 332 333 333 332 33 33 232".split()
for line in perm("EHGCFADB"):
    #print(all(str(line.index(i)+1) in matrix[line.index(j)] for j,i in graph))
    if all(str(line.index(i)+1) in matrix[line.index(j)] for j,i in graph):
        print(*line)