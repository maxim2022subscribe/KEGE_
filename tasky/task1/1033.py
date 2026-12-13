from itertools import permutations as perm

graph = "DG GA AF FH HC CB BD DE BE EH GF".split()
matrix = "234 157 147 138 268 58 23 456".split()
alph = "".join(sorted("FEDGBCHA"))
print("1 2 3 4 5 6 7 8")
for line in perm(alph):
    #print(all(str(line.index(i)+1) in matrix[line.index(j)] for j,i in graph))
    if all(str(line.index(i)+1) in matrix[line.index(j)] for j,i in graph):
        print(*line)