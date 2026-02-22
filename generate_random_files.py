import os

# Define os tamanhos dos arquivos em bytes
file_sizes = {
    "AES_SHA": [8, 64, 512, 4096, 32768, 262144, 2097152],
    "RSA": [2, 4, 8, 16, 32, 64, 128]
}

# Obter os tamanhos únicos (união das listas)
unique_sizes = sorted(set(file_sizes["AES_SHA"] + file_sizes["RSA"]))

# Diretório para salvar os arquivos
output_dir = "generated_files"
os.makedirs(output_dir, exist_ok=True)

def generate_random_file(filename, size):
    """Cria um arquivo com conteúdo binário aleatório de um determinado tamanho."""
    with open(filename, "wb") as f:
        f.write(os.urandom(size))

# Gerar um arquivo para cada tamanho único, com nome "size_<tamanho>.bin"
for size in unique_sizes:
    filename = os.path.join(output_dir, f"size_{size}.bin")
    generate_random_file(filename, size)
    print(f"Gerado {filename} ({size} bytes)")

print("Geração de arquivos completa.")

