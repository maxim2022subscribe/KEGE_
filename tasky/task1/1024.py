from itertools import permutations as perm

graph = "ED DG GA AH HF FE FB BC BH CG".split()
matrix = "478 38 256 15 34 37 168 127".split()
alph = "".join(sorted("FEDGBCHA"))
print("1 2 3 4 5 6 7 8")
for line in perm(alph):
    #print(all(str(line.index(i)+1) in matrix[line.index(j)] for j,i in graph))
    if all(str(line.index(i)+1) in matrix[line.index(j)] for j,i in graph):
        print(*line)