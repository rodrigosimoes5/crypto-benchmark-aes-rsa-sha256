import os
import webbrowser

index_html = """
<html>
<head><title>Crypto Performance Analysis</title></head>
<body>
<h1>Crypto Performance Analysis</h1>
<ul>
    <li><a href="aes_enc_dec_with_error.html">AES Encryption & Decryption Times </a></li>\n
    <li><a href="sha256_time_with_error.html">SHA-256 Hash Generation Time </a></li>\n
    <li><a href="rsa_enc_dec_with_error.html">RSA Encryption & Decryption Times </a></li>\n
    <li><a href="aes_vs_rsa_enc_with_error.html">AES vs RSA Encryption Times </a></li>\n
    <li><a href="aes_vs_sha_with_error.html">AES vs SHA-256 Hashing Times </a></li>\n
</ul>
</body>
</html>
"""

# Salvar a página inicial atualizada
with open("index.html", "w") as f:
    f.write(index_html)

# Adicionar botão de voltar nos gráficos com erro
for filename in ["aes_enc_dec_with_error.html", "sha256_time_with_error.html", "rsa_enc_dec_with_error.html", 
                 "aes_vs_rsa_enc_with_error.html", "aes_vs_sha_with_error.html"]:
    if os.path.exists(filename):
        with open(filename, "r", encoding="utf-8") as f:
            content = f.read()
        back_button = '<br><a href="index.html" style="display:block;margin-top:20px;font-size:20px;">Voltar à página inicial</a>'
        content = content.replace("</body>", back_button + "</body>")
        with open(filename, "w", encoding="utf-8") as f:
            f.write(content)

# Abrir página inicial atualizada no navegador
webbrowser.open("index.html")
