# Lista de processos: (nome, tempo de chegada, tempo de execução)
processos = [
    ("P1", 0, 5),
    ("P2", 1, 3),
    ("P3", 2, 8),
    ("P4", 3, 6)
]

tempo_atual = 0
tempo_total_cpu = 0
resultados = []

for nome, chegada, duracao in sorted(processos, key=lambda x: x[1]):
    if tempo_atual < chegada:
        tempo_atual = chegada  # Espera o processo chegar

    tempo_espera = tempo_atual - chegada
    tempo_resposta = tempo_espera
    turnaround = tempo_espera + duracao

    tempo_atual += duracao
    tempo_total_cpu += duracao

    resultados.append({
        "Processo": nome,
        "Chegada": chegada,
        "Duração": duracao,
        "Espera": tempo_espera,
        "Resposta": tempo_resposta,
        "Turnaround": turnaround
    })

# Cálculo final dos indicadores
throughput = len(processos) / tempo_atual
utilizacao_cpu = (tempo_total_cpu / tempo_atual) * 100

# Exibindo resultados
print(f"{'Processo':<8}{'Chegada':<8}{'Duração':<9}{'Espera':<8}{'Resposta':<9}{'Turnaround':<10}")
for r in resultados:
    print(f"{r['Processo']:<8}{r['Chegada']:<8}{r['Duração']:<9}{r['Espera']:<8}{r['Resposta']:<9}{r['Turnaround']:<10}")

print(f"\nUtilização da CPU: {utilizacao_cpu:.2f}%")
print(f"Throughput: {throughput:.2f} processos/tempo")