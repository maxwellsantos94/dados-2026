joao = {"Maria", "Pedro", "Lucas", "Julia"}
marina = {"Pedro", "Julia", "Amanda", "Carlos"}

# Quem são as pessoas em comum que eles eguem
print(joao.intersection(marina))
print(joao & marina)

# Quem apenas Marina segue e João não?
print(marina - joao)

# Quantas pessoas diferentes são seguidads pelos dois? 6
print(len(marina.union(joao)))
