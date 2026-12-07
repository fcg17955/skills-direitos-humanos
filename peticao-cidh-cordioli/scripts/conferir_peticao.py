#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Confere a fonte da peticao a CIDH (formato de references/redacao-pelo-formulario.md).

Uso: python conferir_peticao.py <peticao.md> [quadro.tsv] [--envio --limite N] [--limpa SAIDA]

Aponta onde reler; nao decide nem autoriza envio. ERRO reprova (saida 1);
RELER pede leitura humana. Opcao desconhecida encerra com saida 2.
--envio   confere a copia que vai ao Portal: exige o quadro, exige --limite,
          e pendencia, paragrafo provisorio e linha ::: passam a ERRO.
--limite  tamanho maximo de um campo, em caracteres, medido no Portal.
--limpa   grava em SAIDA a copia sem as linhas ::: (orientacao ao advogado);
          a conferencia --envio roda depois sobre essa copia.

Colunas do quadro: paragrafo, anexos, artigos, via, objecao, resposta, pedidos.
A coluna via aceita: "<processo>, <dd/mm/aaaa da notificacao final>";
"31.2.a: <fatos>", "31.2.b: <fatos>" ou "31.2.c: <fatos>" (excecao ao
esgotamento, com o prazo razoavel justificado na peticao); "contexto"
(fato sem pedido proprio); "pendente" (proibido em --envio).
"""
import csv
import re
import sys
from pathlib import Path

CONHECIDAS = {"--envio", "--limite", "--limpa"}
bruto = sys.argv[1:]
args, opcoes, i = [], {}, 0
while i < len(bruto):
    a = bruto[i]
    if a.startswith("--"):
        if a not in CONHECIDAS:
            sys.stderr.write("opcao desconhecida: %s (aceitas: %s)\n" % (a, ", ".join(sorted(CONHECIDAS))))
            sys.exit(2)
        if a in ("--limite", "--limpa"):
            if i + 1 >= len(bruto):
                sys.stderr.write("%s exige um valor\n" % a)
                sys.exit(2)
            opcoes[a] = bruto[i + 1]
            i += 2
            continue
        opcoes[a] = True
    else:
        args.append(a)
    i += 1
if not args:
    sys.exit(__doc__)
envio = "--envio" in opcoes
limite = None
if "--limite" in opcoes:
    try:
        limite = int(opcoes["--limite"])
    except ValueError:
        sys.stderr.write("--limite exige numero inteiro\n")
        sys.exit(2)
fonte = Path(args[0])
texto = fonte.read_text(encoding="utf-8")
quadro_path = Path(args[1]) if len(args) > 1 else None

if "--limpa" in opcoes:
    saida = Path(opcoes["--limpa"])
    limpas = [l for l in texto.split("\n") if not l.startswith(":::")]
    saida.write_text("\n".join(limpas), encoding="utf-8", newline="\n")
    print("copia sem linhas ::: gravada em", saida, "| linhas retiradas:",
          texto.count("\n:::") + (1 if texto.startswith(":::") else 0))
    print("Rode agora: python conferir_peticao.py", saida, "<quadro.tsv> --envio --limite N")
    sys.exit(0)

erros, reler = [], []
RE_SEC = re.compile(r"^##\s+(?:Se[cç][aã]o\s+)?(\d+)\b")
RE_CAMPO = re.compile(r"^###\s+(?:(\d+)\.(\d+)|(\d+)\.?)\s+(.*)$")
RE_PAR = re.compile(r"^(\d+)\.(\d+)\.(\d+)\.?\s")
RE_PROV = re.compile(r"^\d+\.\d+\.\+")
RE_PAR_RUIM = re.compile(r"^(\d+\.\d+\.\d+-?[A-Za-z]\b|[IVX]+\.\d+\.\d+|\d+\.\d+\.0\b)")
ANX = r"\d{1,3}(?:-[A-Z])?"
RE_ANEXO = re.compile(r"\bAnexos?\s+(%s(?:(?:\s*,\s*|\s+e\s+|\s+a\s+)%s)*)" % (ANX, ANX))
RE_ROL = re.compile(r"^Anexo\s+(%s)[.:]" % ANX)
RE_ART = re.compile(r"\barts?\.\s*((?:\d+(?:\.\d+)?(?:\.[a-z])?)(?:(?:\s*,\s*|\s+e\s+)\d+(?:\.\d+)?(?:\.[a-z])?)*)", re.I)
RE_PEND = re.compile(r"\[PENDENTE:[^\]]*\]|\*\*\[[^\]]+\]\*\*")
RE_DATA = re.compile(r"\b\d{2}/\d{2}/\d{4}\b")
RE_EXC = re.compile(r"^31\.2\.[abc]\s*:\s*(.+)$")


def norm(a):
    m = re.match(r"0*(\d+)(-[A-Z])?$", a.strip())
    return (m.group(1) + (m.group(2) or "")) if m else a.strip()


def anexos_da_citacao(grupo):
    """Expande "1 a 3" em 1, 2, 3; intervalo com letra volta para releitura."""
    nums = []
    for t in re.split(r"\s*,\s*|\s+e\s+", grupo):
        m = re.match(r"^(%s)\s+a\s+(%s)$" % (ANX, ANX), t.strip())
        if m:
            ini, fim = m.group(1), m.group(2)
            if "-" in ini or "-" in fim:
                reler.append("intervalo de anexos com letra (%s): cite um a um" % t.strip())
                nums += [norm(ini), norm(fim)]
            elif int(fim) < int(ini):
                erros.append("intervalo de anexos invertido: %s" % t.strip())
            else:
                nums += [str(k) for k in range(int(ini), int(fim) + 1)]
        else:
            nums += [norm(x) for x in re.findall(ANX, t)]
    return nums


# ---------- leitura da estrutura
campos = {}          # chave -> {"id":"2.2", "rotulo":..., "linhas":[...], "pars":[...]}
ordem_campos = []
vistos_id = {}
atual, sec = None, None
pedidos_pars, em_pedidos = set(), False
for n, linha in enumerate(texto.split("\n"), 1):
    m = RE_CAMPO.match(linha)
    if m and (m.group(1) or sec):
        cid = "%s.%s" % (m.group(1), m.group(2)) if m.group(1) else "%s.%s" % (sec, m.group(3))
        vistos_id[cid] = vistos_id.get(cid, 0) + 1
        atual = cid if vistos_id[cid] == 1 else "%s#%d" % (cid, vistos_id[cid])
        if vistos_id[cid] > 1:
            erros.append("linha %d: campo %s aparece mais de uma vez" % (n, cid))
        campos[atual] = {"id": cid, "rotulo": m.group(4), "linhas": [], "pars": []}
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
    if atual is None:
        continue
    if linha.startswith(":::"):
        if envio:
            erros.append("linha %d: orientacao ao advogado (:::) na copia de envio; use --limpa" % n)
        continue
    campos[atual]["linhas"].append(linha)
    if RE_PAR_RUIM.match(linha):
        erros.append("linha %d: numero de paragrafo com letra, romano ou zero: %s" % (n, linha[:30]))
    if RE_PROV.match(linha):
        (erros if envio else reler).append("linha %d: paragrafo provisorio (%s); rode renumerar.py" % (n, linha[:12]))
    m = RE_PAR.match(linha)
    if m:
        num = "%s.%s.%s" % m.groups()[:3]
        campos[atual]["pars"].append((num, n))
        if em_pedidos:
            pedidos_pars.add(num)

print("=" * 70)
print("CONFERENCIA:", fonte.name, "| campos:", len(campos), "| modo:", "ENVIO" if envio else "trabalho")
if not campos:
    erros.append("nenhum campo reconhecido ('## Secao N' e '### C. rotulo'); nada foi conferido")
if envio and not quadro_path:
    erros.append("modo de envio sem quadro do caso: a conferencia de fato, via, objecao e pedido nao roda")
if envio and limite is None:
    erros.append("modo de envio sem --limite: informe o limite de caracteres medido no Portal")

# ---------- 1. numeracao
print("\n[1] NUMERACAO DOS PARAGRAFOS")
todos_pars, onde = set(), {}
for c in ordem_campos:
    cid = campos[c]["id"]
    esperado = 1
    for num, n in campos[c]["pars"]:
        if num in todos_pars:
            erros.append("linha %d: paragrafo %s repetido" % (n, num))
        todos_pars.add(num)
        onde[num] = c
        s, k, o = num.split(".")
        if "%s.%s" % (s, k) != cid:
            erros.append("linha %d: paragrafo %s fora do campo %s" % (n, num, cid))
        elif int(o) != esperado:
            erros.append("linha %d: paragrafo %s, esperado %s.%d" % (n, num, cid, esperado))
        esperado = int(o) + 1 if "%s.%s" % (s, k) == cid else esperado + 1
print("    paragrafos numerados:", len(todos_pars))
if campos and not todos_pars:
    erros.append("nenhum paragrafo numerado (S.C.N.) encontrado")
for m in re.finditer(r"§§?\s*((?:\d+\.\d+\.\d+)(?:(?:\s*,\s*|\s+e\s+|\s+a\s+)\d+\.\d+\.\d+)*)", texto):
    for num in re.findall(r"\d+\.\d+\.\d+", m.group(1)):
        if num not in todos_pars:
            erros.append("remissao a paragrafo inexistente: § %s" % num)

relato = [c for c in ordem_campos if "relato" in campos[c]["rotulo"].lower()]
pars_relato = [num for c in relato for num, _ in campos[c]["pars"]]
if campos and not relato:
    reler.append("nenhum campo com 'relato' no rotulo: a cobertura dos fatos pelo quadro nao foi medida")

# ---------- 2. anexos citados e rol
print("\n[2] ANEXOS: CITADOS E ARROLADOS")
rol = [norm(m.group(1)) for linha in texto.split("\n") for m in [RE_ROL.match(linha)] if m]
citados = set()
for linha in texto.split("\n"):
    if RE_ROL.match(linha) or linha.startswith(":::"):
        continue
    for m in RE_ANEXO.finditer(linha):
        citados.update(anexos_da_citacao(m.group(1)))
print("    no rol:", len(rol), "| citados no texto:", len(citados))
for a in sorted(citados - set(rol)):
    erros.append("Anexo %s citado e nao arrolado" % a)
for a in sorted(set(rol) - citados):
    reler.append("Anexo %s arrolado e nunca citado no texto" % a)
for a in sorted({x for x in rol if rol.count(x) > 1}):
    erros.append("Anexo %s arrolado mais de uma vez" % a)

# ---------- 3. quadro do caso
cobertura = None
if quadro_path:
    print("\n[3] QUADRO DO CASO:", quadro_path.name)
    linhas = list(csv.DictReader(quadro_path.open(encoding="utf-8"), delimiter="\t"))
    faltam = {"paragrafo", "anexos", "artigos", "via", "objecao", "resposta", "pedidos"} - set(linhas[0].keys() if linhas else [])
    if not linhas:
        erros.append("quadro vazio")
    elif faltam:
        erros.append("quadro sem as colunas: %s" % ", ".join(sorted(faltam)))
    arts_quadro, pedidos_quadro, pars_quadro = set(), set(), set()
    sep = lambda v: [x.strip() for x in (v or "").split(";") if x.strip()]
    for i, r in enumerate(linhas, 2):
        p = (r.get("paragrafo") or "").strip()
        pars_quadro.add(p)
        if p not in todos_pars:
            erros.append("quadro, linha %d: paragrafo %s nao existe na peticao" % (i, p))
        elif p in pedidos_pars:
            erros.append("quadro, linha %d: o paragrafo %s e um pedido, nao um fato" % (i, p))
        elif p not in pars_relato:
            reler.append("quadro, linha %d: paragrafo %s fora do campo do relato; confirme que e fato" % (i, p))
        if not sep(r.get("anexos")):
            erros.append("quadro, linha %d (§ %s): fato sem anexo" % (i, p))
        for a in sep(r.get("anexos")):
            if norm(a) not in rol:
                erros.append("quadro, linha %d: Anexo %s nao esta no rol" % (i, a))
        via = (r.get("via") or "").strip()
        vl = via.lower()
        if not via:
            erros.append("quadro, linha %d (§ %s): via vazia" % (i, p))
        elif vl == "contexto":
            if sep(r.get("pedidos")):
                erros.append("quadro, linha %d (§ %s): fato de contexto com pedido proprio" % (i, p))
        elif vl == "pendente":
            (erros if envio else reler).append("quadro, linha %d (§ %s): via pendente" % (i, p))
        elif vl.startswith("31.2"):
            m = RE_EXC.match(vl)
            if not m or len(m.group(1).strip()) < 10:
                erros.append("quadro, linha %d (§ %s): excecao ao esgotamento sem alinea (a, b ou c) ou sem os fatos que a sustentam" % (i, p))
            else:
                reler.append("quadro, linha %d (§ %s): excecao %s; a peticao justifica o prazo razoavel (Regulamento, art. 32.2)?" % (i, p, vl[:6]))
        elif not RE_DATA.search(via) or len(RE_DATA.sub("", via).strip(" ,;-")) < 3:
            erros.append("quadro, linha %d (§ %s): via '%s' sem processo e data da notificacao final (dd/mm/aaaa), nem 31.2.x, contexto ou pendente" % (i, p, via[:30]))
        obj, resp = (r.get("objecao") or "").strip(), (r.get("resposta") or "").strip()
        if obj and resp not in todos_pars:
            erros.append("quadro, linha %d (§ %s): objecao sem paragrafo de resposta" % (i, p))
        elif obj and resp in pedidos_pars:
            reler.append("quadro, linha %d (§ %s): a resposta a objecao e um pedido (§ %s); responda nos fatos ou nos direitos" % (i, p, resp))
        if not obj:
            reler.append("quadro, linha %d (§ %s): nenhuma objecao prevista" % (i, p))
        arts_quadro.update(sep(r.get("artigos")))
        for q in sep(r.get("pedidos")):
            pedidos_quadro.add(q)
            if q not in todos_pars:
                erros.append("quadro, linha %d: pedido %s nao existe na peticao" % (i, q))
            elif q not in pedidos_pars:
                erros.append("quadro, linha %d: %s esta na coluna pedidos e nao e paragrafo de pedido" % (i, q))
    sem_linha = [x for x in pars_relato if x not in pars_quadro]
    for x in sem_linha:
        reler.append("paragrafo %s do relato sem linha no quadro (fato sem prova, via e objecao conferidas?)" % x)
    cobertura = (len(pars_relato) - len(sem_linha), len(pars_relato))
    campo_dir = [c for c in ordem_campos if "direito" in campos[c]["rotulo"].lower()]
    arts_texto = set()
    for c in campo_dir:
        for linha in campos[c]["linhas"]:
            cabeca = linha[:160]          # o artigo alegado vem no comeco do paragrafo
            for m in RE_ART.finditer(cabeca):
                arts_texto.update(re.findall(r"\d+(?:\.\d+)?(?:\.[a-z])?", m.group(1)))
    for a in sorted(arts_texto - arts_quadro):
        reler.append("art. %s aparece no comeco de paragrafo do campo dos direitos e nao tem fato no quadro" % a)
    for a in sorted(arts_quadro - arts_texto):
        reler.append("art. %s esta no quadro e nao abre paragrafo do campo dos direitos" % a)
    for q in sorted(pedidos_pars - pedidos_quadro):
        erros.append("pedido § %s sem fato no quadro" % q)
    print("    linhas:", len(linhas), "| artigos:", len(arts_quadro), "| pedidos ligados:", len(pedidos_quadro),
          "| paragrafos do relato com linha: %d de %d" % cobertura)
else:
    print("\n[3] QUADRO DO CASO: nao informado; conferencia de fato, via, artigo, objecao e pedido NAO feita")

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
print("\n[5] TAMANHO DE CADA CAMPO (limite %s)" % ("%d caracteres" % limite if limite else "nao informado"))
for c in ordem_campos:
    tam = len("\n".join(campos[c]["linhas"]).strip())
    marca = ""
    if limite and tam > limite:
        marca = "  ERRO: passa do limite"
        erros.append("campo %s com %d caracteres" % (campos[c]["id"], tam))
    print("    %-6s %7d  %s%s" % (c, tam, campos[c]["rotulo"][:40], marca))
pend = RE_PEND.findall(texto)
print("\n[6] PENDENCIAS ABERTAS:", len(pend))
for p in pend:
    (erros if envio else reler).append("pendencia aberta: %s" % p[:90])

print("\n" + "=" * 70)
for r in reler:
    print("RELER:", r)
for e in erros:
    print("ERRO: ", e)
alcance = "conferencia estrutural"
if not quadro_path:
    alcance += " PARCIAL (sem quadro)"
elif cobertura and cobertura[0] < cobertura[1]:
    alcance += " com cobertura incompleta do relato (%d de %d)" % cobertura
print("ALCANCE: %s; nao julga o merito nem autoriza o envio." % alcance)
print("RESULTADO: %d erro(s), %d ponto(s) a reler" % (len(erros), len(reler)))
sys.exit(1 if erros else 0)
