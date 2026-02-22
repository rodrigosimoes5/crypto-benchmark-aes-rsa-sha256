import pandas as pd
import matplotlib.pyplot as plt

# Carregar dados do CSV para AES benchmark normal
aes_csv_file = "aes_benchmark_results.csv"
df_aes = pd.read_csv(aes_csv_file)

# Carregar dados do CSV para AES benchmark de tamanho fixo
aes_fixed_csv_file = "aes_fixed_size_benchmark.csv"
df_aes_fixed = pd.read_csv(aes_fixed_csv_file)

df_aes['AES Encrypt Time'] *= 1_000_000  
df_aes['AES Decrypt Time'] *= 1_000_000  
df_aes_fixed['AES Encrypt Time'] *= 1_000_000
df_aes_fixed['AES Encrypt Time'] *= 1_000_000

# Filtrar apenas os dados para arquivos de 32 KB (32768 bytes)
df_aes_32kb = df_aes[df_aes["File Size"] == 32768]

# Função para gerar e salvar gráficos como imagem padrão
def plot_and_save(x, y_values, labels, title, xlabel, ylabel, filename):
    plt.figure(figsize=(8, 5))  # Define o tamanho do gráfico

    for y, label in zip(y_values, labels):
        plt.plot(x, y, marker='o', label=label)

    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.title(title)
    plt.legend()
    plt.grid(True)
 

    # Salvar o gráfico como imagem (por padrão, será PNG)
    plt.savefig(filename, bbox_inches='tight', dpi=300)
    plt.close()

# Gerar gráfico para aes_benchmark_results.csv (32KB - 10 Runs)
plot_and_save(df_aes_32kb["Run"], [df_aes_32kb["AES Encrypt Time"], df_aes_32kb["AES Decrypt Time"]], 
              ["AES Encryption", "AES Decryption"], "AES Performance Over 10 Runs Using 10 Distinct 32KB Files", 
              "Run Number", "Time (µs)", "aes_32kb_distinct_files.png")

# Gerar gráfico para aes_fixed_size_benchmark.csv
plot_and_save(df_aes_fixed["Run"], [df_aes_fixed["AES Encrypt Time"], df_aes_fixed["AES Decrypt Time"]], 
              ["AES Encryption", "AES Decryption"], "AES Performance Over 10 Runs Using the Same 32KB File", 
              "Run Number", "Time (µs)", "aes_32kb_fixed_file.png")

