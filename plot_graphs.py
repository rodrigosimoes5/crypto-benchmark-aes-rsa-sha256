import pandas as pd
import plotly.express as px

# 📂 Carregar dados dos arquivos Excel para AES, SHA-256 e RSA
aes_excel_file = "aes_benchmark_results.csv"
df_aes = pd.read_csv(aes_excel_file)

sha_excel_file = "sha256_benchmark_results.csv"
df_sha = pd.read_csv(sha_excel_file)

rsa_excel_file = "rsa_benchmark_results.csv"
df_rsa = pd.read_csv(rsa_excel_file)

# Converter os tempos para microsegundos (1 segundo = 1.000.000 microsegundos)
df_aes['AES Encrypt Time'] *= 1_000_000  
df_aes['AES Decrypt Time'] *= 1_000_000  
df_sha['SHA-256 Hash Time'] *= 1_000_000
df_rsa['RSA Decrypt Time'] *= 1_000_000


# AES: Mean, Variance, Std Dev
df_stats_aes = df_aes.groupby('File Size').agg({
    'AES Encrypt Time': ['mean', 'var', 'std'],
    'AES Decrypt Time': ['mean', 'var', 'std']
}).reset_index()
df_stats_aes.columns = ['File Size', 'AES Encrypt Mean', 'AES Encrypt Var', 'AES Encrypt Std',
                        'AES Decrypt Mean', 'AES Decrypt Var', 'AES Decrypt Std']

# SHA-256: Mean, Variance, Std Dev
df_stats_sha = df_sha.groupby('File Size').agg({
    'SHA-256 Hash Time': ['mean', 'var', 'std']
}).reset_index()
df_stats_sha.columns = ['File Size', 'SHA256 Mean', 'SHA256 Var', 'SHA256 Std']

# RSA: Mean, Variance, Std Dev
df_stats_rsa = df_rsa.groupby('File Size').agg({
    'RSA Encrypt Time': ['mean', 'var', 'std'],
    'RSA Decrypt Time': ['mean', 'var', 'std']
}).reset_index()
df_stats_rsa.columns = ['File Size', 'RSA Encrypt Mean', 'RSA Encrypt Var', 'RSA Encrypt Std',
                        'RSA Decrypt Mean', 'RSA Decrypt Var', 'RSA Decrypt Std']


# Prepare "average-only" DataFrames for plotting
df_avg_aes = df_stats_aes[['File Size', 'AES Encrypt Mean', 'AES Decrypt Mean']].rename(columns={
    'AES Encrypt Mean': 'AES Encrypt Time',
    'AES Decrypt Mean': 'AES Decrypt Time'
})

df_avg_sha = df_stats_sha[['File Size', 'SHA256 Mean']].rename(columns={
    'SHA256 Mean': 'SHA-256 Hash Time'
})

df_avg_rsa = df_stats_rsa[['File Size', 'RSA Encrypt Mean', 'RSA Decrypt Mean']].rename(columns={
    'RSA Encrypt Mean': 'RSA Encrypt Time',
    'RSA Decrypt Mean': 'RSA Decrypt Time'
})

# Filtrar apenas os tamanhos de arquivo 8 e 64 para comparar AES e RSA
df_aes_filtered = df_avg_aes[df_avg_aes['File Size'].isin([8, 64])]
df_rsa_filtered = df_avg_rsa[df_avg_rsa['File Size'].isin([8, 64])]

# 🎨 Função para gerar gráficos interativos com erro (desvio padrão)
def plot_interactive(x, y_values, labels, error_values, title, xlabel, ylabel, filename):
    fig = px.line(title=title)
    
    for y, label, err in zip(y_values, labels, error_values):
        fig.add_scatter(
            x=x, y=y, mode="lines+markers", name=label,
            error_y=dict(type='data', array=err, visible=True),
            hovertemplate=f"<b>{xlabel}</b>: %{{x}}<br><b>{ylabel}</b>: %{{y}}<extra></extra>"
        )
    
    fig.update_layout(
        xaxis=dict(title=xlabel, type="log", tickvals=[10**i for i in range(1, 10)], ticktext=[f'10^{i}' for i in range(1, 10)]),  
        yaxis=dict(title=ylabel, type="log", tickvals=[10**i for i in range(1, 10)], ticktext=[f'10^{i}' for i in range(1, 10)]),
        hovermode="closest"
    )

    fig.write_html(filename)

# 📊 Gerar gráficos com erro (desvio padrão)
plot_interactive(df_avg_aes["File Size"], 
                 [df_avg_aes["AES Encrypt Time"], df_avg_aes["AES Decrypt Time"]],
                 ["AES Encryption", "AES Decryption"],
                 [df_stats_aes['AES Encrypt Std'], df_stats_aes['AES Decrypt Std']],
                 "AES Encryption & Decryption Times", 
                 "File Size (bytes)", "Time (µs)", "aes_enc_dec_with_error.html")

plot_interactive(df_avg_sha['File Size'], 
                 [df_avg_sha['SHA-256 Hash Time']], 
                 ["SHA-256 Hashing"], 
                 [df_stats_sha['SHA256 Std']], 
                 "SHA-256 Hash Generation Time", 
                 "File Size (bytes)", "Time (µs)", "sha256_time_with_error.html")

plot_interactive(df_avg_rsa["File Size"], 
                 [df_avg_rsa["RSA Encrypt Time"], df_avg_rsa["RSA Decrypt Time"]], 
                 ["RSA Encryption", "RSA Decryption"],
                 [df_stats_rsa['RSA Encrypt Std'], df_stats_rsa['RSA Decrypt Std']],
                 "RSA Encryption & Decryption Times", 
                 "File Size (bytes)", "Time (µs)", "rsa_enc_dec_with_error.html")

plot_interactive(df_aes_filtered["File Size"], 
                 [df_aes_filtered["AES Encrypt Time"], df_rsa_filtered["RSA Encrypt Time"]], 
                 ["AES Encryption", "RSA Encryption"],
                 [df_stats_aes['AES Encrypt Std'], df_stats_rsa['RSA Encrypt Std']],
                 "AES vs RSA Encryption Times", 
                 "File Size (bytes)", "Time (µs)", "aes_vs_rsa_enc_with_error.html")

plot_interactive(df_avg_aes["File Size"], 
                 [df_avg_aes["AES Encrypt Time"], df_avg_sha["SHA-256 Hash Time"]], 
                 ["AES Encryption", "SHA-256 Hashing"],
                 [df_stats_aes['AES Encrypt Std'], df_stats_sha['SHA256 Std']],
                 "AES Encryption vs SHA-256 Hashing Times", 
                 "File Size (bytes)", "Time (µs)", "aes_vs_sha_with_error.html")

