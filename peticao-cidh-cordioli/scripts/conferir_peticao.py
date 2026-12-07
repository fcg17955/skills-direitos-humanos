#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Confere a fonte da peticao a CIDH (formato de references/redacao-pelo-formulario.md).

Uso: python conferir_peticao.py <peticao.md> [quadro.tsv] [--envio] [--limite N]

Aponta onde reler; nao decide. ERRO reprova (saida 1); RELER pede leitura humana.
--envio   pendencia aberta passa a ser ERRO.
--limite  tamanho maximo de um campo, em caracteres (padrao 60000; medir no Portal).
"""
import csv
import re
import sys
from pathlib import Path

args = [a for a in sys.argv[1:] if not a.startswith("--")]
envio = "--envio" in sys.argv
limite = 60000
if "--limite" in sys.argv:
    limite = int(sys.argv[sys.argv.index("--limite") + 1])
    args = [a for a in args if a != str(limite)]
if not args:
    sys.exit(__doc__)
texto = Path(args[0]).read_text(encoding="utf-8")
quadro_path = Path(args[1]) if len(args) > 1 else None

erros, reler = [], []
RE_SEC = re.compile(r"^##\s+(?:Se[cç][aã]o\s+)?(\d+)\b")
RE_CAMPO = re.compile(r"^###\s+(?:(\d+)\.(\d+)|(\d+)\.?)\s+(.*)$")
RE_PAR = re.compile(r"^(\d+)\.(\d+)\.(\d+)\.?\s")
RE_PAR_RUIM = re.compile(r"^(\d+\.\d+\.\d+-?[A-Za-z]\b|[IVX]+\.\d+\.\d+|\d+\.\d+\.0\b)")
RE_ANEXO = re.compile(r"\bAnexos?\s+((?:\d{1,3}(?:-[A-Z])?)(?:(?:\s*,\s*|\s+e\s+|\s+a\s+)\d{1,3}(?:-[A-Z])?)*)")
RE_ROL = re.compile(r"^Anexo\s+(\d{1,3}(?:-[A-Z])?)[.:]")
RE_ART = re.compile(r"\barts?\.\s*((?:\d+(?:\.\d+)?(?:\.[a-z])?)(?:(?:\s*,\s*|\s+e\s+)\d+(?:\.\d+)?(?:\.[a-z])?)*)", re.I)
RE_PEND = re.compile(r"\[PENDENTE:[^\]]*\]|\*\*\[[^\]]+\]\*\*")


def norm(a):
    m = re.match(r"0*(\d+)(-[A-Z])?$", a.strip())
    return (m.group(1) + (m.group(2) or "")) if m else a.strip()


# ---------- leitura da estrutura
campos = {}          # "2.2" -> {"rotulo":..., "linhas":[...], "pars":[...]}
ordem_campos = []
atual, sec = None, None
pedidos_pars, em_pedidos = set(), False
for n, linha in enumerate(texto.split("\n"), 1):
    m = RE_CAMPO.match(linha)
    if m and (m.group(1) or sec):
        atual = "%s.%s" % (m.group(1), m.group(2)) if m.group(1) else "%s.%s" % (sec, m.group(3))
        campos[atual] = {"rotulo": m.group(4), "linhas": [], "pars": []}
        ordem_campos.append(atual)
        em_pedidos = "pedido" in m.group(4).lower()
        continue
    if linha.startswith("## "):
        ms = RE_SEC.match(linha)
        sec, atual, em_pedidos = (ms.group(1) if ms else None), None, False
        continue
    if linha.startswith("#### "):
        em_pedidos = "pedido" in linha.lower()
        continue
    if atual is None or linha.startswith(":::"):
        continue
    campos[atual]["linhas"].append(linha)
    if RE_PAR_RUIM.match(linha):
        erros.append("linha %d: numero de paragrafo com letra, romano ou zero: %s" % (n, linha[:30]))
    m = RE_PAR.match(linha)
    if m:
        num = "%s.%s.%s" % m.groups()[:3]
        campos[atual]["pars"].append((num, n))
        if em_pedidos:
            pedidos_pars.add(num)

print("=" * 70)
print("CONFERENCIA:", Path(args[0]).name, "| campos:", len(campos))

# ---------- 1. numeracao
print("\n[1] NUMERACAO DOS PARAGRAFOS")
todos_pars = set()
for c in ordem_campos:
    esperado = 1
    for num, n in campos[c]["pars"]:
        todos_pars.add(num)
        s, k, o = num.split(".")
        if "%s.%s" % (s, k) != c:
            erros.append("linha %d: paragrafo %s fora do campo %s" % (n, num, c))
        elif int(o) != esperado:
            erros.append("linha %d: paragrafo %s, esperado %s.%d" % (n, num, c, esperado))
        esperado = int(o) + 1 if "%s.%s" % (s, k) == c else esperado + 1
print("    paragrafos numerados:", len(todos_pars))
for m in re.finditer(r"§§?\s*((?:\d+\.\d+\.\d+)(?:(?:\s*,\s*|\s+e\s+|\s+a\s+)\d+\.\d+\.\d+)*)", texto):
    for num in re.findall(r"\d+\.\d+\.\d+", m.group(1)):
        if num not in todos_pars:
            erros.append("remissao a paragrafo inexistente: § %s" % num)

# ---------- 2. anexos citados e rol
print("\n[2] ANEXOS: CITADOS E ARROLADOS")
rol = [norm(m.group(1)) for linha in texto.split("\n") for m in [RE_ROL.match(linha)] if m]
citados = set()
for linha in texto.split("\n"):
    if RE_ROL.match(linha) or linha.startswith(":::"):
        continue
    for m in RE_ANEXO.finditer(linha):
        for a in re.findall(r"\d{1,3}(?:-[A-Z])?", m.group(1)):
            citados.add(norm(a))
print("    no rol:", len(rol), "| citados no texto:", len(citados))
for a in sorted(citados - set(rol)):
    erros.append("Anexo %s citado e nao arrolado" % a)
for a in sorted(set(rol) - citados):
    reler.append("Anexo %s arrolado e nunca citado no texto" % a)
for a in sorted({x for x in rol if rol.count(x) > 1}):
    erros.append("Anexo %s arrolado mais de uma vez" % a)

# ---------- 3. quadro do caso
if quadro_path:
    print("\n[3] QUADRO DO CASO:", quadro_path.name)
    linhas = list(csv.DictReader(quadro_path.open(encoding="utf-8"), delimiter="\t"))
    faltam = {"paragrafo", "anexos", "artigos", "via", "objecao", "resposta", "pedidos"} - set(linhas[0].keys() if linhas else [])
    if faltam:
        erros.append("quadro sem as colunas: %s" % ", ".join(sorted(faltam)))
    arts_quadro, pedidos_quadro = set(), set()
    sep = lambda v: [x.strip() for x in (v or "").split(";") if x.strip()]
    for i, r in enumerate(linhas, 2):
        p = (r.get("paragrafo") or "").strip()
        if p not in todos_pars:
            erros.append("quadro, linha %d: paragrafo %s nao existe na peticao" % (i, p))
        if not sep(r.get("anexos")):
            erros.append("quadro, linha %d (§ %s): fato sem anexo" % (i, p))
        for a in sep(r.get("anexos")):
            if norm(a) not in rol:
                erros.append("quadro, linha %d: Anexo %s nao esta no rol" % (i, a))
        via = (r.get("via") or "").strip()
        if not via:
            erros.append("quadro, linha %d (§ %s): sem via interna nem 'contexto'" % (i, p))
        if via.lower() == "contexto" and sep(r.get("pedidos")):
            erros.append("quadro, linha %d (§ %s): fato de contexto com pedido proprio" % (i, p))
        if (r.get("objecao") or "").strip() and (r.get("resposta") or "").strip() not in todos_pars:
            erros.append("quadro, linha %d (§ %s): objecao sem paragrafo de resposta" % (i, p))
        if not (r.get("objecao") or "").strip():
            reler.append("quadro, linha %d (§ %s): nenhuma objecao prevista" % (i, p))
        arts_quadro.update(sep(r.get("artigos")))
        for q in sep(r.get("pedidos")):
            pedidos_quadro.add(q)
            if q not in todos_pars:
                erros.append("quadro, linha %d: pedido %s nao existe na peticao" % (i, q))
    campo_dir = [c for c in ordem_campos if "direito" in campos[c]["rotulo"].lower()]
    arts_texto = set()
    for c in campo_dir:
        for linha in campos[c]["linhas"]:
            cabeca = linha[:160]          # o artigo alegado vem no comeco do paragrafo
            for m in RE_ART.finditer(cabeca):
                arts_texto.update(re.findall(r"\d+(?:\.\d+)?(?:\.[a-z])?", m.group(1)))
    for a in sorted(arts_texto - arts_quadro):
        reler.append("art. %s aparece no comeco de paragrafo do campo dos direitos e nao tem fato no quadro" % a)
    for q in sorted(pedidos_pars - pedidos_quadro):
        erros.append("pedido § %s sem fato no quadro" % q)
    print("    linhas:", len(linhas), "| artigos:", len(arts_quadro), "| pedidos ligados:", len(pedidos_quadro))
else:
    print("\n[3] QUADRO DO CASO: nao informado; conferencia de fato, artigo, objecao e pedido NAO feita")

# ---------- 4. siglas
print("\n[4] SIGLA USADA ANTES DE DEFINIDA (forma da casa: nome por extenso — SIGLA)")
corpo = "\n".join(l for l in texto.split("\n") if not l.startswith((":::", "#")))
corpo = re.sub(r"https?://\S+", " ", corpo)
corpo = RE_PEND.sub(" ", corpo)
vistas = {}
for m in re.finditer(r"(?<![\w/-])([A-ZÁÉÍÓÚÂÊÔÃÕÇ]{2,8}(?:-[A-Z]{2})?)(?![\w/])", corpo):
    s = m.group(1)
    if re.fullmatch(r"[IVXLCDM]+", s) or s in vistas:
        continue
    antes = corpo[max(0, m.start() - 3):m.start()]
    vistas[s] = "— " in antes or "– " in antes
for s in [k for k, definida in vistas.items() if not definida]:
    reler.append("sigla %s: a primeira ocorrencia nao vem depois de travessao" % s)
print("    siglas distintas:", len(vistas))

# ---------- 5. tamanho dos campos e pendencias
print("\n[5] TAMANHO DE CADA CAMPO (limite %d caracteres)" % limite)
for c in ordem_campos:
    tam = len("\n".join(campos[c]["linhas"]).strip())
    marca = ""
    if tam > limite:
        marca = "  ERRO: passa do limite"
        erros.append("campo %s com %d caracteres" % (c, tam))
    print("    %-6s %7d  %s%s" % (c, tam, campos[c]["rotulo"][:40], marca))
pend = RE_PEND.findall(texto)
print("\n[6] PENDENCIAS ABERTAS:", len(pend))
for p in pend:
    (erros if envio else reler).append("pendencia aberta: %s" % p[:90])
if envio and any(l.startswith(":::") for l in texto.split("\n")):
    reler.append("ha linhas de orientacao ao advogado (:::); nao colar no Portal")

print("\n" + "=" * 70)
for r in reler:
    print("RELER:", r)
for e in erros:
    print("ERRO: ", e)
print("RESULTADO: %d erro(s), %d ponto(s) a reler" % (len(erros), len(reler)))
sys.exit(1 if erros else 0)
