#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Gera o indice dos anexos da peticao e confere a pasta contra o rol.

Uso: python indice_anexos.py <pasta_dos_anexos> [peticao.md] [--limite-mb N]

Le os arquivos de nome "Anexo_NN_descricao.ext" ou "Anexo_NN-X_descricao.ext",
grava INDICE_anexos.md na pasta (guardando a versao anterior em _arquivo/versoes)
e acusa: arquivo acima do limite, numero repetido, anexo do rol sem arquivo e
arquivo sem linha no rol. Os campos "Origem" e "Estado" de cada anexo sao
preenchidos a mao e preservados de uma geracao para a outra.
"""
import datetime
import hashlib
import re
import shutil
import sys
from pathlib import Path

args = [a for a in sys.argv[1:] if not a.startswith("--")]
limite_mb = 40.0
if "--limite-mb" in sys.argv:
    limite_mb = float(sys.argv[sys.argv.index("--limite-mb") + 1])
    args = [a for a in args if a != sys.argv[sys.argv.index("--limite-mb") + 1]]
if not args:
    sys.exit(__doc__)
pasta = Path(args[0])
peticao = Path(args[1]) if len(args) > 1 else None
RE_NOME = re.compile(r"^Anexo_(\d{1,3}(?:-[A-Z])?)_(.+)\.(\w+)$")


def norm(a):
    m = re.match(r"0*(\d+)(-[A-Z])?$", a)
    return m.group(1) + (m.group(2) or "")


def paginas(p):
    if p.suffix.lower() != ".pdf":
        return None
    try:
        import fitz  # PyMuPDF
        with fitz.open(p) as d:
            return d.page_count
    except Exception:
        return None


def chave(a):
    m = re.match(r"(\d+)(-[A-Z])?$", a)
    return (int(m.group(1)), m.group(2) or "")


indice = pasta / "INDICE_anexos.md"
manual = {}
if indice.exists():
    bloco = None
    for linha in indice.read_text(encoding="utf-8").split("\n"):
        m = re.match(r"^## Anexo (\S+?):", linha)
        if m:
            bloco = norm(m.group(1))
            manual[bloco] = {}
        elif bloco and linha.startswith(("Origem:", "Estado:")):
            k, v = linha.split(":", 1)
            manual[bloco][k] = v.strip()
    destino = pasta / "_arquivo" / "versoes"
    destino.mkdir(parents=True, exist_ok=True)
    carimbo = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    shutil.copy2(indice, destino / ("INDICE_anexos_%s.md" % carimbo))

achados, problemas = {}, []
for p in sorted(pasta.iterdir()):
    m = RE_NOME.match(p.name) if p.is_file() else None
    if not m:
        continue
    num = norm(m.group(1))
    if num in achados:
        problemas.append("numero repetido: Anexo %s (%s e %s)" % (num, achados[num]["nome"], p.name))
    mb = p.stat().st_size / 1048576
    if mb > limite_mb:
        problemas.append("%s tem %.1f MB, acima do limite de %.0f MB" % (p.name, mb, limite_mb))
    achados[num] = {"nome": p.name, "mb": mb, "pag": paginas(p),
                    "sha": hashlib.sha256(p.read_bytes()).hexdigest().upper(),
                    "titulo": m.group(2).replace("_", " ")}

saida = ["# Índice dos anexos da petição", "",
         "Gerado por indice_anexos.py em %s. O SHA-256 é o do arquivo da pasta." % datetime.date.today().strftime("%d/%m/%Y"), ""]
for num in sorted(achados, key=chave):
    a = achados[num]
    pg = "%d páginas, " % a["pag"] if a["pag"] else ""
    saida += ["## Anexo %s: %s" % (num, a["titulo"]), "",
              "Arquivo: %s (%s%.2f MB)." % (a["nome"], pg, a["mb"]), "",
              "SHA-256: %s." % a["sha"], "",
              "Origem: %s" % manual.get(num, {}).get("Origem", "**[processo, evento ou folha; ou endereço e data da captura]**"), "",
              "Estado: %s" % manual.get(num, {}).get("Estado", "**[completo, ou o que falta]**"), ""]
indice.write_text("\n".join(saida), encoding="utf-8", newline="\n")
print("gravado", indice, "| anexos:", len(achados))

if peticao:
    rol = {norm(m.group(1)) for linha in peticao.read_text(encoding="utf-8").split("\n")
           for m in [re.match(r"^Anexo\s+(\d{1,3}(?:-[A-Z])?)[.:]", linha)] if m}
    for a in sorted(rol - set(achados), key=chave):
        problemas.append("Anexo %s está no rol e não tem arquivo na pasta" % a)
    for a in sorted(set(achados) - rol, key=chave):
        problemas.append("Anexo %s tem arquivo na pasta e não está no rol" % a)
for num in sorted(achados, key=chave):
    if "**[" in manual.get(num, {}).get("Origem", "**["):
        problemas.append("Anexo %s sem origem anotada no índice" % num)
for p in problemas:
    print("APONTAMENTO:", p)
print("RESULTADO: %d apontamento(s)" % len(problemas))
sys.exit(1 if problemas else 0)
