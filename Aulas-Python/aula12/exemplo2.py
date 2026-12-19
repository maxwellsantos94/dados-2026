from platform import python_branch

python = {"Ana", "Bruno", "Carlos", "Daniel"}
ia = {"Carlos", "Daniel", "Eduardo", "Fernanda"}
web = {"Ana", "Carlos", "Gabriel", "Helena"}

# Quem paritcipou de pelo menos um dos minicursos?
print(python | ia | web)
print(python.union(ia).union(web))

# Quem participou dos três minicursos?
print(python & ia & web)
print(python.intersection(ia).intersection(web))

# Quem participou somente do curso de web?
print(web - ia - python)
print(web.difference(ia).difference(python))

# Quantas pessoas participaram dos cursos?
print(len(python.union(ia).union(web)))
