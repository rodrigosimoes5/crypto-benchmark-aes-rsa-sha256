import os
import pandas as pd
import timeit
from generate_random_files import generate_random_file
from aes_benchmark import aes_encrypt, aes_decrypt, KEY, NONCE
from sha256_benchmark import sha256_hash
from rsa_benchmark import rsa_encrypt, rsa_decrypt, generate_rsa_key

# Diretório de arquivos gerados
generated_files_dir = "generated_files"
os.makedirs(generated_files_dir, exist_ok=True)

# Remover arquivos antigos antes de gerar novos
for filename in os.listdir(generated_files_dir):
    file_path = os.path.join(generated_files_dir, filename)
    os.remove(file_path)

# Nome dos arquivos CSV
aes_csv_file = "aes_benchmark_results.csv"
sha_csv_file = "sha256_benchmark_results.csv"
rsa_csv_file = "rsa_benchmark_results.csv"

# Definição dos tamanhos dos arquivos
aes_sha_sizes = {8, 64, 512, 4096, 32768, 262144, 2097152}
rsa_sizes = {2, 4, 8, 16, 32, 64, 128}

# Criar ou carregar DataFrames existentes
def load_or_create_df(file, columns):
    return pd.read_csv(file) if os.path.exists(file) else pd.DataFrame(columns=columns)

df_aes = load_or_create_df(aes_csv_file, ["File Size", "AES Encrypt Time", "AES Decrypt Time", "Run"])
df_sha = load_or_create_df(sha_csv_file, ["File Size", "SHA-256 Hash Time", "Run"])
df_rsa = load_or_create_df(rsa_csv_file, ["File Size", "RSA Encrypt Time", "RSA Decrypt Time", "Run"])

# Número de execuções
num_runs = 10

# Gerar chaves RSA
private_key, public_key = generate_rsa_key()

# Loop para os tamanhos de arquivos combinados
for size in sorted(aes_sha_sizes | rsa_sizes):  # Ordena e combina os tamanhos únicos
    for run in range(1, num_runs + 1):
        file_path = os.path.join(generated_files_dir, f"size_{size}.bin")
        generate_random_file(file_path, size)
        
        with open(file_path, "rb") as f:
            data = f.read()

        # Executar AES e SHA-256 apenas para os tamanhos permitidos
        if size in aes_sha_sizes:
            # AES Encryption
            start_enc = timeit.default_timer()
            encrypted_data = aes_encrypt(data, KEY, NONCE)
            enc_time = timeit.default_timer() - start_enc

            # AES Decryption
            start_dec = timeit.default_timer()
            aes_decrypt(encrypted_data, KEY, NONCE)
            dec_time = timeit.default_timer() - start_dec

            # SHA-256 Hash
            start_hash = timeit.default_timer()
            sha256_hash(data)
            hash_time = timeit.default_timer() - start_hash

            # Adicionar resultados aos DataFrames
            df_aes.loc[len(df_aes)] = [size, enc_time, dec_time, run]
            df_sha.loc[len(df_sha)] = [size, hash_time, run]

            print(f"Run {run} - Processed {size} bytes: AES Encrypt = {enc_time:.6f}s, AES Decrypt = {dec_time:.6f}s, SHA-256 = {hash_time:.6f}s")

        # Executar RSA apenas para os tamanhos permitidos
        if size in rsa_sizes:
            # RSA Encryption
            start_rsa_enc = timeit.default_timer()
            rsa_encrypted = rsa_encrypt(data, public_key)
            rsa_enc_time = timeit.default_timer() - start_rsa_enc

            # RSA Decryption
            start_rsa_dec = timeit.default_timer()
            rsa_decrypt(rsa_encrypted, private_key)
            rsa_dec_time = timeit.default_timer() - start_rsa_dec

            # Adicionar resultados ao DataFrame RSA
            df_rsa.loc[len(df_rsa)] = [size, rsa_enc_time, rsa_dec_time, run]

            print(f"Run {run} - Processed {size} bytes: RSA Encrypt = {rsa_enc_time:.6f}s, RSA Decrypt = {rsa_dec_time:.6f}s")

# Salvar resultados nos arquivos CSV
df_aes.to_csv(aes_csv_file, index=False)
df_sha.to_csv(sha_csv_file, index=False)
df_rsa.to_csv(rsa_csv_file, index=False)
print(f"Results saved in {aes_csv_file}, {sha_csv_file}, and {rsa_csv_file}")

