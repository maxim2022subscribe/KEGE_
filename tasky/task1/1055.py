from itertools import permutations as perm

graph = "HA AD DF FB BC CH HE AE EB GD GF".split()
matrix = "567 38 248 367 168 145 14 235".split()
alph = "".join(sorted("FEDGBCHA"))
print("1 2 3 4 5 6 7 8")
for line in perm(alph):
    #print(all(str(line.index(i)+1) in matrix[line.index(j)] for j,i in graph))
    if all(str(line.index(i)+1) in matrix[line.index(j)] for j,i in graph):
        print(*line)