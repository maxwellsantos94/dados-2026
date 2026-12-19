
import dados
import financeiro

# Criando serviços fictícios para teste
dados.servicos = [
    {
        "codigo": 1,
        "placa": "ABC1234",
        "descricao": "Troca de óleo",
        "valor": 180.00,
        "data_entrada": "13/12/2026",
        "status": "Em andamento",
        "data_conclusao": None
    },
    {
        "codigo": 2,
        "placa": "XYZ5678",
        "descricao": "Alinhamento",
        "valor": 100.00,
        "data_entrada": "13/12/2026",
        "status": "Finalizado",
        "data_conclusao": "13/12/2026"
    },
    {
        "codigo": 3,
        "placa": "DEF1234",
        "descricao": "Revisão completa",
        "valor": 450.00,
        "data_entrada": "13/12/2026",
        "status": "Em andamento",
        "data_conclusao": None
    }
]

# Testando o faturamento
financeiro.faturamento()

# Testando a finalização
financeiro.finalizar_servico()

# Consultando novamente o faturamento
financeiro.faturamento()
