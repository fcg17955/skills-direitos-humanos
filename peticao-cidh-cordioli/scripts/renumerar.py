#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Renumera os paragrafos de cada campo da peticao e corrige as remissoes.

Uso: python renumerar.py <peticao.md> [quadro.tsv] [--gravar]

Cada paragrafo numerado de um campo ("### C. rotulo" sob "## Secao S", ou
"### S.C rotulo") passa a S.C.1, S.C.2, ...
na ordem em que aparece. Paragrafo novo entra com o numero "S.C.+" (ou qualquer
numero provisorio do campo) e recebe o definitivo. As remissoes "§ S.C.N" do
texto e as colunas paragrafo, resposta e pedidos do quadro seguem o mapa.
Sem --gravar, so mostra o mapa. Com --gravar, guarda copia em _arquivo/versoes.
"""
import datetime
import re
import shutil
import sys
from pathlib import Path

args = [a for a in sys.argv[1:] if not a.startswith("--")]
gravar = "--gravar" in sys.argv
if not args:
    sys.exit(__doc__)
fonte = Path(args[0])
quadro = Path(args[1]) if len(args) > 1 else None
linhas = fonte.read_text(encoding="utf-8").split("\n")

RE_SEC = re.compile(r"^##\s+(?:Se[cç][aã]o\s+)?(\d+)\b")
RE_CAMPO = re.compile(r"^###\s+(?:(\d+)\.(\d+)|(\d+)\.?)\s")
RE_PAR = re.compile(r"^(\d+\.\d+\.(?:\d+|\+)(?:-?[A-Za-z])?)(\.?\s)")
mapa, campo, conta, novas, sec = {}, None, 0, [], None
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
                sys.exit("numero repetido na fonte: %s; corrija antes de renumerar" % velho)
            mapa[velho] = novo
        linha = novo + linha[len(velho):]
    novas.append(linha)

mudou = {v: n for v, n in mapa.items() if v != n}
RE_REF = re.compile(r"(§§?\s*)((?:\d+\.\d+\.\d+(?:-?[A-Za-z])?)(?:(?:\s*,\s*|\s+e\s+|\s+a\s+)\d+\.\d+\.\d+(?:-?[A-Za-z])?)*)")
RE_NUM = re.compile(r"\d+\.\d+\.\d+(?:-?[A-Za-z])?")
orfas = set()


def troca_num(m):
    v = m.group(0)
    if v not in mapa:
        orfas.add(v)
        return v
    return mapa[v]


def troca_ref(m):
    return m.group(1) + RE_NUM.sub(troca_num, m.group(2))


saida = []
for linha in novas:
    m = RE_PAR.match(linha)
    if m:  # nao tocar no numero do proprio paragrafo, ja definitivo
        saida.append(m.group(1) + m.group(2) + RE_REF.sub(troca_ref, linha[m.end():]))
    else:
        saida.append(RE_REF.sub(troca_ref, linha))

print("paragrafos:", len(mapa), "| renumerados:", len(mudou))
for v, n in mudou.items():
    print("   %s -> %s" % (v, n))
for o in sorted(orfas):
    print("REMISSAO SEM DESTINO: §", o)

if gravar:
    carimbo = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    for arq in [fonte] + ([quadro] if quadro else []):
        dest = arq.parent / "_arquivo" / "versoes"
        dest.mkdir(parents=True, exist_ok=True)
        shutil.copy2(arq, dest / ("%s_%s%s" % (arq.stem, carimbo, arq.suffix)))
    fonte.write_text("\n".join(saida), encoding="utf-8", newline="\n")
    if quadro:
        q = quadro.read_text(encoding="utf-8").split("\n")
        cab = q[0].split("\t")
        alvo = [i for i, c in enumerate(cab) if c.strip() in ("paragrafo", "resposta", "pedidos")]
        for i in range(1, len(q)):
            cel = q[i].split("\t")
            for j in alvo:
                if j < len(cel):
                    cel[j] = RE_NUM.sub(lambda m: mapa.get(m.group(0), m.group(0)), cel[j])
            q[i] = "\t".join(cel)
        quadro.write_text("\n".join(q), encoding="utf-8", newline="\n")
    print("gravado; copias anteriores em _arquivo/versoes, sufixo", carimbo)
sys.exit(1 if orfas else 0)
