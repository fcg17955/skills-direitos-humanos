#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Gera o indice dos anexos da peticao e confere a pasta contra o rol.

Uso: python indice_anexos.py <pasta_dos_anexos> [peticao.md] [--limite-mb N]

Le os arquivos de nome "Anexo_NN_descricao.ext" ou "Anexo_NN-X_descricao.ext",
grava INDICE_anexos.md na pasta (guardando a versao anterior em _arquivo/versoes)
e acusa: arquivo vazio, acima do limite ou fora do padrao de nome; numero
repetido (nesse caso o indice NAO e gravado); PDF ilegivel ou sem paginas;
anexo do rol sem arquivo e arquivo sem linha no rol; origem, data do documento
ou estado em branco ou pendente.

Os campos "Origem", "Data do documento" e "Estado" sao preenchidos a mao e
passam de uma geracao para a outra SO enquanto o arquivo for o mesmo (mesmo
SHA-256). Se o arquivo mudou, a origem anterior fica registrada, o estado
volta a pendente e o indice pede nova conferencia.
"""
import datetime
import hashlib
import re
import shutil
import sys
from pathlib import Path

bruto = sys.argv[1:]
args, limite_mb, i = [], 40.0, 0
while i < len(bruto):
    a = bruto[i]
    if a == "--limite-mb":
        if i + 1 >= len(bruto):
            sys.exit("--limite-mb exige um valor")
        limite_mb = float(bruto[i + 1])
        i += 2
        continue
    if a.startswith("--"):
        sys.stderr.write("opcao desconhecida: %s (aceita: --limite-mb)\n" % a)
        sys.exit(2)
    args.append(a)
    i += 1
if not args:
    sys.exit(__doc__)
pasta = Path(args[0])
peticao = Path(args[1]) if len(args) > 1 else None
RE_NOME = re.compile(r"^Anexo_(\d{1,3}(?:-[A-Z])?)_(.+)\.(\w+)$")
IGNORAR = {"INDICE_anexos.md"}
PEND_ORIGEM = "**[processo, evento ou folha; ou endereço e data da captura]**"
PEND_DATA = "**[data do documento principal, dd/mm/aaaa]**"
PEND_ESTADO = "**[completo, ou o que falta]**"
CAMPOS = ("Origem", "Data do documento", "Estado", "SHA-256")


def norm(a):
    m = re.match(r"0*(\d+)(-[A-Z])?$", a)
    return m.group(1) + (m.group(2) or "")


def paginas(p):
    """Devolve (numero, aviso). numero None quando nao se contou."""
    if p.suffix.lower() != ".pdf":
        return None, None
    try:
        import fitz  # PyMuPDF
    except ImportError:
        return None, "PyMuPDF ausente: paginas nao contadas"
    try:
        with fitz.open(p) as d:
            n = d.page_count
    except Exception as e:
        return None, "PDF ilegivel (%s)" % str(e)[:60]
    if n == 0:
        return 0, "PDF sem paginas"
    return n, None


def chave(a):
    m = re.match(r"(\d+)(-[A-Z])?$", a)
    return (int(m.group(1)), m.group(2) or "")


def pendente(v):
    return (not v) or "**[" in v


indice = pasta / "INDICE_anexos.md"
manual = {}
if indice.exists():
    bloco = None
    for linha in indice.read_text(encoding="utf-8").split("\n"):
        m = re.match(r"^## Anexo (\S+?):", linha)
        if m:
            bloco = norm(m.group(1))
            manual[bloco] = {}
        elif bloco and linha.split(":", 1)[0] in CAMPOS:
            k, v = linha.split(":", 1)
            manual[bloco][k] = v.strip().rstrip(".") if k == "SHA-256" else v.strip()

achados, problemas, fora = {}, [], []
repetidos = False
for p in sorted(pasta.iterdir()):
    if p.is_dir() or p.name in IGNORAR:
        continue
    m = RE_NOME.match(p.name)
    if not m:
        fora.append(p.name)
        continue
    num = norm(m.group(1))
    if num in achados:
        problemas.append("numero repetido: Anexo %s (%s e %s)" % (num, achados[num]["nome"], p.name))
        repetidos = True
        continue
    dados = p.read_bytes()
    mb = len(dados) / 1048576
    if not dados:
        problemas.append("%s esta vazio (0 bytes)" % p.name)
    if mb > limite_mb:
        problemas.append("%s tem %.1f MB, acima do limite de %.0f MB" % (p.name, mb, limite_mb))
    pag, aviso = paginas(p)
    if aviso:
        problemas.append("%s: %s" % (p.name, aviso))
    achados[num] = {"nome": p.name, "mb": mb, "pag": pag,
                    "sha": hashlib.sha256(dados).hexdigest().upper(),
                    "titulo": m.group(2).replace("_", " ")}
for nome in fora:
    problemas.append("arquivo fora do padrao Anexo_NN_descricao.ext, deixado fora do indice: %s" % nome)

if repetidos:
    for p in problemas:
        print("APONTAMENTO:", p)
    print("indice NAO gravado: ha numero de anexo repetido; resolva antes de gerar")
    print("RESULTADO: %d apontamento(s)" % len(problemas))
    sys.exit(1)

hoje = datetime.date.today().strftime("%d/%m/%Y")
saida = ["# Índice dos anexos da petição", "",
         "Gerado por indice_anexos.py em %s. O SHA-256 é o do arquivo da pasta; "
         "origem, data do documento e estado valem só para o arquivo com esse SHA-256." % hoje, ""]
trocados = []
for num in sorted(achados, key=chave):
    a = achados[num]
    ant = manual.get(num, {})
    origem = ant.get("Origem", PEND_ORIGEM) or PEND_ORIGEM
    data = ant.get("Data do documento", PEND_DATA) or PEND_DATA
    estado = ant.get("Estado", PEND_ESTADO) or PEND_ESTADO
    sha_ant = ant.get("SHA-256", "")
    if sha_ant and sha_ant != a["sha"]:
        trocados.append(num)
        origem = "**[revalidar: o arquivo mudou em %s; origem anotada para o arquivo anterior: %s]**" % (hoje, origem)
        data = "**[revalidar: %s]**" % data
        estado = "**[revalidar: arquivo novo; SHA-256 anterior %s]**" % sha_ant
    pg = "%d páginas, " % a["pag"] if a["pag"] else ""
    saida += ["## Anexo %s: %s" % (num, a["titulo"]), "",
              "Arquivo: %s (%s%.2f MB)." % (a["nome"], pg, a["mb"]), "",
              "SHA-256: %s" % a["sha"], "",
              "Origem: %s" % origem, "",
              "Data do documento: %s" % data, "",
              "Estado: %s" % estado, ""]

if indice.exists():
    destino = pasta / "_arquivo" / "versoes"
    destino.mkdir(parents=True, exist_ok=True)
    carimbo = datetime.datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    shutil.copy2(indice, destino / ("INDICE_anexos_%s.md" % carimbo))
indice.write_text("\n".join(saida), encoding="utf-8", newline="\n")
print("gravado", indice, "| anexos:", len(achados))

for num in trocados:
    problemas.append("Anexo %s: o arquivo mudou desde o indice anterior; origem, data e estado voltaram a pendente" % num)
if peticao:
    rol = {norm(m.group(1)) for linha in peticao.read_text(encoding="utf-8").split("\n")
           for m in [re.match(r"^Anexo\s+(\d{1,3}(?:-[A-Z])?)[.:]", linha)] if m}
    for a in sorted(rol - set(achados), key=chave):
        problemas.append("Anexo %s está no rol e não tem arquivo na pasta" % a)
    for a in sorted(set(achados) - rol, key=chave):
        problemas.append("Anexo %s tem arquivo na pasta e não está no rol" % a)
for num in sorted(achados, key=chave):
    if num in trocados:
        continue
    ant = manual.get(num, {})
    if pendente(ant.get("Origem")):
        problemas.append("Anexo %s sem origem anotada no índice" % num)
    if pendente(ant.get("Data do documento")):
        problemas.append("Anexo %s sem data do documento no índice" % num)
    if pendente(ant.get("Estado")):
        problemas.append("Anexo %s com estado pendente ou em branco no índice" % num)
for p in problemas:
    print("APONTAMENTO:", p)
print("RESULTADO: %d apontamento(s)" % len(problemas))
sys.exit(1 if problemas else 0)
