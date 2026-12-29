import os
import sys

def remove_prefix(directory, prefix):
    for filename in os.listdir(directory):
        if filename.startswith(prefix):
            old_path = os.path.join(directory, filename)
            new_filename = filename[len(prefix):]  # Remove o prefixo
            new_path = os.path.join(directory, new_filename)

            # No Linux, os.rename sobrescreve o destino sem avisar
            if os.path.lexists(new_path):
                print(f"Aviso: {filename} não foi renomeado, o destino já existe: {new_path}")
                continue

            os.rename(old_path, new_path)

if __name__ == "__main__":
    # Pasta e prefixo podem vir por argumento; o que faltar é perguntado
    directory = sys.argv[1] if len(sys.argv) > 1 else input("Digite o caminho da pasta: ")
    prefix = sys.argv[2] if len(sys.argv) > 2 else input("Digite o prefixo a ser removido: ")

    if not prefix:
        print("Erro: informe o prefixo a ser removido.")
        sys.exit(1)

    remove_prefix(directory, prefix)
