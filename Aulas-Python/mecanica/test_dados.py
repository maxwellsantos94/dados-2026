
import dados

# Adicionando um cliente de teste
dados.clientes.append({
    "codigo": 1,
    "nome": "João Silva",
    "telefone": "24999999999",
    "cpf": "12345678900"
})

dados.clientes.append({
    "codigo": 2,
    "nome": "Maria Silva",
    "telefone": "24999999999",
    "cpf": "12345678901"
})

dados.clientes.append({
    "codigo": 3,
    "nome": "Cleber Silva",
    "telefone": "24999999999",
    "cpf": "12345678902"
})

# Salvando os dados
dados.salvar_dados()

# Limpando a lista para simular o fechamento do programa
dados.clientes.clear()

# Carregando os dados novamente
dados.carregar_dados()

# Exibindo os clientes recuperados
print(dados.clientes)
