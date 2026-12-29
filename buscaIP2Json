import json
import sys

if len(sys.argv) < 2:
    print("Uso correto:")
    print(f"python {sys.argv[0]} caminho/do/arquivo.json")
    sys.exit(1)

# Caminho para o arquivo JSON
file_path = sys.argv[1]

# Carregar o conteúdo do arquivo
with open(file_path, 'r') as file:
    data = json.load(file)

# Filtrar os ip_prefixes com as condições fornecidas
filtered_ip_prefixes = [
    prefix['ip_prefix']
    for prefix in data.get('prefixes', [])
    if prefix.get('network_border_group') in {'us-east-1', 'GLOBAL'}
]

# Remover repetidos e ordenar
unique_ip_prefixes = sorted(set(filtered_ip_prefixes))

for ip in unique_ip_prefixes:
    print(ip)
