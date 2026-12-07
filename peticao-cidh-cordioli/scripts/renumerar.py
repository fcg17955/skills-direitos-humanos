#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Renumera os paragrafos de cada campo da peticao e corrige as remissoes.

Uso: python renumerar.py <peticao.md> [quadro.tsv] [--gravar]

Cada paragrafo numerado de um campo ("### C. rotulo" sob "## Secao S", ou
"### S.C rotulo") passa a S.C.1, S.C.2, ... na ordem em que aparece.
Paragrafo novo entra com o numero "S.C.+" e recebe o definitivo. As remissoes
"§ S.C.N" do texto e as colunas paragrafo, resposta e pedidos do quadro seguem
o mapa. Nao se toca no que esta entre aspas (" ", “ ”, « ») nem em linha que
comeca por ">", que sao transcricao.

Antes de gravar, todas as remissoes do texto e do quadro sao conferidas contra
a numeracao ATUAL: havendo remissao sem destino ou numero repetido, nada e
gravado (saida 1). Sem --gravar, so mostra o mapa. Com --gravar, guarda copia
dos dois arquivos em _arquivo/versoes, grava ambos em arquivos temporarios e
so entao os troca; se a segunda troca falhar, a primeira e desfeita.
"""
import datetime
import os
import re
import shutil
import sys
from pathlib import Path

bruto = sys.argv[1:]
for a in bruto:
    if a.startswith("--") and a != "--gravar":
        sys.stderr.write("opcao desconhecida: %s (aceita: --gravar)\n" % a)
        sys.exit(2)
args = [a for a in bruto if not a.startswith("--")]
gravar = "--gravar" in bruto
if not args:
    sys.exit(__doc__)
fonte = Path(args[0])
quadro = Path(args[1]) if len(args) > 1 else None
texto_original = fonte.read_text(encoding="utf-8")
linhas = texto_original.split("\n")

RE_SEC = re.compile(r"^##\s+(?:Se[cç][aã]o\s+)?(\d+)\b")
RE_CAMPO = re.compile(r"^###\s+(?:(\d+)\.(\d+)|(\d+)\.?)\s")
RE_PAR = re.compile(r"^(\d+\.\d+\.(?:\d+|\+)(?:-?[A-Za-z])?)(\.?\s)")
RE_REF = re.compile(r"(§§?\s*)((?:\d+\.\d+\.\d+(?:-?[A-Za-z])?)(?:(?:\s*,\s*|\s+e\s+|\s+a\s+)\d+\.\d+\.\d+(?:-?[A-Za-z])?)*)")
RE_NUM = re.compile(r"\d+\.\d+\.\d+(?:-?[A-Za-z])?")
RE_ASPAS = re.compile(r"(\"[^\"\n]*\"|“[^”\n]*”|«[^»\n]*»)")
COLUNAS = ("paragrafo", "resposta", "pedidos")

mapa, campo, conta, novas, sec, repetidos = {}, None, 0, [], None, []
for linha in linhas:
    m = RE_CAMPO.match(linha)
    if m and (m.group(1) or sec):
        campo, conta = ("%s.%s" % (m.group(1), m.group(2)) if m.group(1) else "%s.%s" % (sec, m.group(3))), 0
    elif linha.startswith("## "):
        ms = RE_SEC.match(linha)
        sec, campo = (ms.group(1) if ms else None), None
    m = RE_PAR.match(linha) if campo and not linha.startswith(":::") else None
    if m:
        conta += 1
        novo = "%s.%d" % (campo, conta)
        velho = m.group(1)
        if not velho.endswith("+"):
            if velho in mapa:
                repetidos.append(velho)
            mapa[velho] = novo
        linha = novo + linha[len(velho):]
    novas.append(linha)


def fora_de_aspas(trecho, funcao):
    """Aplica funcao so aos pedacos de trecho que nao estao entre aspas."""
    partes = RE_ASPAS.split(trecho)
    return "".join(p if k % 2 else funcao(p) for k, p in enumerate(partes))


# ---------- 1. conferencia de todas as remissoes ANTES de qualquer gravacao
orfas = []
for n, linha in enumerate(linhas, 1):
    if linha.startswith(">"):
        continue
    m = RE_PAR.match(linha)
    resto = linha[m.end():] if m else linha
    for k, pedaco in enumerate(RE_ASPAS.split(resto)):
        if k % 2:
            continue
        for r in RE_REF.finditer(pedaco):
            for x in RE_NUM.findall(r.group(2)):
                if x not in mapa:
                    orfas.append("texto, linha %d: § %s" % (n, x))
q_linhas = None
if quadro:
    q_texto = quadro.read_text(encoding="utf-8")
    q_linhas = q_texto.split("\n")
    cab = q_linhas[0].split("\t")
    alvo = [i for i, c in enumerate(cab) if c.strip() in COLUNAS]
    for n in range(1, len(q_linhas)):
        cel = q_linhas[n].split("\t")
        for j in alvo:
            if j < len(cel):
                for x in RE_NUM.findall(cel[j]):
                    if x not in mapa:
                        orfas.append("quadro, linha %d, coluna %s: %s" % (n + 1, cab[j].strip(), x))

mudou = {v: n for v, n in mapa.items() if v != n}
print("paragrafos:", len(mapa), "| renumerados:", len(mudou))
for v, n in mudou.items():
    print("   %s -> %s" % (v, n))
for r in sorted(set(repetidos)):
    print("NUMERO REPETIDO NA FONTE:", r)
for o in orfas:
    print("REMISSAO SEM DESTINO:", o)
if repetidos or orfas:
    print("NADA FOI GRAVADO: corrija as remissoes e os numeros acima na numeracao atual e rode de novo.")
    sys.exit(1)


# ---------- 2. montagem do texto novo
def troca_ref(m):
    return m.group(1) + RE_NUM.sub(lambda k: mapa[k.group(0)], m.group(2))


saida = []
for linha in novas:
    if linha.startswith(">"):
        saida.append(linha)
        continue
    m = RE_PAR.match(linha)
    if m:  # o numero do proprio paragrafo ja esta definitivo
        saida.append(m.group(1) + m.group(2) + fora_de_aspas(linha[m.end():], lambda p: RE_REF.sub(troca_ref, p)))
    else:
        saida.append(fora_de_aspas(linha, lambda p: RE_REF.sub(troca_ref, p)))
texto_novo = "\n".join(saida)

q_novo = None
if q_linhas is not None:
    cab = q_linhas[0].split("\t")
    alvo = [i for i, c in enumerate(cab) if c.strip() in COLUNAS]
    novo_q = [q_linhas[0]]
    for n in range(1, len(q_linhas)):
        cel = q_linhas[n].split("\t")
        for j in alvo:
            if j < len(cel):
                cel[j] = RE_NUM.sub(lambda k: mapa[k.group(0)], cel[j])
        novo_q.append("\t".join(cel))
    q_novo = "\n".join(novo_q)

if not gravar:
    print("(simulacao: use --gravar para gravar)")
    sys.exit(0)

# ---------- 3. gravacao conjunta
carimbo = datetime.datetime.now().strftime("%Y%m%d_%H%M%S_%f")
pares = [(fonte, texto_novo)] + ([(quadro, q_novo)] if quadro else [])
copias = []
for arq, _ in pares:
    dest = arq.parent / "_arquivo" / "versoes"
    dest.mkdir(parents=True, exist_ok=True)
    c = dest / ("%s_%s%s" % (arq.stem, carimbo, arq.suffix))
    shutil.copy2(arq, c)
    copias.append(c)
temps = []
for arq, conteudo in pares:
    t = arq.with_name(arq.name + ".tmp_" + carimbo)
    t.write_text(conteudo, encoding="utf-8", newline="\n")
    temps.append(t)
feitos = []
try:
    for (arq, _), t in zip(pares, temps):
        os.replace(t, arq)
        feitos.append(arq)
except Exception as e:
    for arq, c in zip([a for a, _ in pares], copias):
        if arq in feitos:
            shutil.copy2(c, arq)
    for t in temps:
        if t.exists():
            t.unlink()
    sys.exit("falha ao gravar (%s); os arquivos voltaram ao estado anterior" % e)
print("gravado; copias anteriores em _arquivo/versoes, sufixo", carimbo)
sys.exit(0)
