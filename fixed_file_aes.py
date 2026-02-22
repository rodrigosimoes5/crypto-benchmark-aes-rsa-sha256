import os
import pandas as pd
import timeit
from generate_random_files import generate_random_file
from aes_benchmark import aes_encrypt, aes_decrypt, KEY, NONCE

# Diretório e nome do arquivo fixo
generated_files_dir = "generated_files"
os.makedirs(generated_files_dir, exist_ok=True)
file_path = os.path.join(generated_files_dir, "fixed_size_32.bin")

# Nome do arquivo CSV
aes_csv_file = "aes_fixed_size_benchmark.csv"

# Criar ou carregar DataFrame existente
def load_or_create_df(file, columns):
    return pd.read_csv(file) if os.path.exists(file) else pd.DataFrame(columns=columns)

df_aes = load_or_create_df(aes_csv_file, ["AES Encrypt Time", "AES Decrypt Time", "Run"])

# Número de execuções
num_runs = 10

# Gerar arquivo fixo de 32 bytes
generate_random_file(file_path, 32)

# Ler os dados do arquivo
with open(file_path, "rb") as f:
    data = f.read()

# Executar testes 10 vezes
for run in range(1, num_runs + 1):
    # AES Encryption
    start_enc = timeit.default_timer()
    encrypted_data = aes_encrypt(data, KEY, NONCE)
    enc_time = timeit.default_timer() - start_enc

    # AES Decryption
    start_dec = timeit.default_timer()
    aes_decrypt(encrypted_data, KEY, NONCE)
    dec_time = timeit.default_timer() - start_dec

    # Adicionar resultados ao DataFrame
    df_aes.loc[len(df_aes)] = [enc_time, dec_time, run]

    print(f"Run {run}: AES Encrypt = {enc_time:.6f}s, AES Decrypt = {dec_time:.6f}s")

# Salvar resultados no arquivo CSV
df_aes.to_csv(aes_csv_file, index=False)
print(f"Results saved in {aes_csv_file}")
