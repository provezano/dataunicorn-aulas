import subprocess
import sys

arquivo = sys.argv[1]
comando = ["pdftotext", "-layout", arquivo, "-"]
texto = subprocess.check_output(comando, text=True)
for n, pagina in enumerate(texto.split("\f")[:-1], 1):
    palavras = len(pagina.split())
    aviso = " <- conferir página" if palavras < 20 else ""
    print(f"página {n}: {palavras} palavras{aviso}")
