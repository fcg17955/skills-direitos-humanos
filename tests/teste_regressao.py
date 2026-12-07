#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Teste de regressao dos tres programas da skill peticao-cidh-cordioli.

Uso: python -X utf8 tests/teste_regressao.py [pasta_dos_scripts]

Roda os cenarios em arquivos ficticios, numa pasta temporaria, e confere a
saida de cada um contra o resultado esperado. Nao usa autos reais nem rede.
Saida 0 quando todos os cenarios passam. Cenario aprovado nao prova que o
programa acerta em todo caso: prova so que ele se comporta como esperado
nos casos escritos aqui.
"""
import os
import re
import runpy
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

base = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent / "peticao-cidh-cordioli" / "scripts"
base = base.resolve()
PROG = {k: base / (k + ".py") for k in ("conferir_peticao", "indice_anexos", "renumerar")}
falhas = []


def run(prog, *args):
    r = subprocess.run([sys.executable, "-X", "utf8", str(PROG[prog]), *map(str, args)],
                       capture_output=True, encoding="utf-8")
    return r.returncode, r.stdout + r.stderr


def put(p, s):
    p.write_text(s, encoding="utf-8")


def get(p):
    return p.read_text(encoding="utf-8")


def espera(rotulo, cond, detalhe=""):
    print("%-4s %s%s" % ("ok" if cond else "FALHA", rotulo, "" if cond else "  <- " + detalhe[-300:]))
    if not cond:
        falhas.append(rotulo)


BODY = """## Seção 2: Fatos
### 2. Relato dos fatos
2.2.1. Ato documentado no Anexo 1.
### 3. Direitos
2.3.1. Art. 8 da Convenção. Resposta à objeção.
## Seção 4: Provas
### 1. Anexos
Anexo 1. Certidão de 01/02/2025.
## Seção 5: Informações
### 1. Informações adicionais
#### Pedidos
5.1.1. Reparar o dano.
"""
TAB = "paragrafo\tanexos\tartigos\tvia\tobjecao\tresposta\tpedidos\n2.2.1\t1\t8\tProcesso 5, 01/03/2025\tPrazo\t2.3.1\t5.1.1\n"
ENVIO = ("--envio", "--limite", "60000")

with TemporaryDirectory() as td:
    t = Path(td)
    p, q, a = t / "peticao.md", t / "quadro.tsv", t / "anexos"
    a.mkdir()

    def confere(body=BODY, tab=TAB, opts=ENVIO):
        put(p, body)
        if tab is not None:
            put(q, tab)
        return run("conferir_peticao", p, *([q] if tab is not None else []), *opts)

    # ---- controles positivos
    rc, out = confere()
    espera("C1 estrutura minima coerente passa", rc == 0, out)
    rc, out = confere(body=BODY + "**[falta certidão]**")
    espera("C2 pendencia reprova no envio", rc == 1, out)
    rc, out = confere(body=BODY.replace("no Anexo 1", "no Anexo 7"))
    espera("C3 anexo fora do rol reprova", rc == 1 and "Anexo 7 citado" in out, out)

    # ---- conferidor
    rc, out = confere(body="", tab=None)
    espera("P1 peticao vazia sem quadro reprova no envio", rc == 1 and "nenhum campo" in out, out)
    rc, out = confere(tab=None)
    espera("P2 envio sem quadro reprova", rc == 1 and "sem quadro" in out, out)
    rc, out = confere(tab=None, opts=())
    espera("P2b trabalho sem quadro diz PARCIAL", rc == 0 and "PARCIAL" in out, out)
    rc, out = confere(body=BODY + "**[falta]**", opts=("--envios",))
    espera("P3 opcao desconhecida e rejeitada", rc == 2, out)
    rc, out = confere(tab=TAB.replace("2.2.1", "5.1.1"))
    espera("P4 pedido usado como fato reprova", rc == 1 and "e um pedido" in out, out)
    rc, out = confere(body=BODY.replace("### 3.", "2.2.2. Outro ato sem linha.\n### 3."))
    espera("P5 fato sem linha no quadro e apontado", "2.2.2 do relato sem linha" in out and "cobertura incompleta" in out, out)
    rc, out = confere(tab=TAB.replace("Processo 5, 01/03/2025", "?"))
    espera("P6 via '?' reprova", rc == 1 and "sem processo e data" in out, out)
    rc, out = confere(body=BODY.replace("### 3.", "2.2.+ Ato provisório.\n### 3."))
    espera("P7 paragrafo provisorio reprova no envio", rc == 1 and "provisorio" in out, out)
    rc, out = confere(body=BODY.replace("### 2.", "### 2. Relato dos fatos\n" + "x" * 60001 + "\n### 2."))
    espera("P8 campo duplicado e excesso aparecem", rc == 1 and "mais de uma vez" in out and "passa do limite" in out, out)
    rc, out = confere(body=BODY.replace("no Anexo 1", "nos Anexos 1 a 3") + "Anexo 3. Outro.\n")
    espera("P9 intervalo 1 a 3 inclui o Anexo 2", rc == 1 and "Anexo 2 citado" in out, out)
    rc, out = confere(body=BODY + "::: Nota privada ao escritório\n")
    espera("P10 linha ::: reprova no envio", rc == 1 and "--limpa" in out, out)
    limpa = t / "limpa.md"
    put(p, BODY + "::: Nota privada ao escritório\n")
    rc, out = run("conferir_peticao", p, "--limpa", limpa)
    espera("P10b --limpa grava copia sem :::", rc == 0 and ":::" not in get(limpa) and "Reparar o dano" in get(limpa), out)
    rc, out = confere(body=BODY.replace("Art. 8", "Art. 25"))
    espera("P11 artigo divergente pede releitura nos dois sentidos", "art. 25 aparece" in out and "art. 8 esta no quadro" in out, out)
    rc, out = confere(tab=TAB.replace("Prazo\t2.3.1", "Prazo\t5.1.1"))
    espera("P12 resposta que e pedido pede releitura", "resposta a objecao e um pedido" in out, out)

    # ---- quatro testes propostos pelo relatorio
    rc, out = confere(tab=TAB.replace("Processo 5, 01/03/2025", "31.2.c: investigacao preliminar aberta ha mais de vinte anos, sem decisao"))
    espera("X1 excecao 31.2.c sem decisao final, com pedido, nao reprova", rc == 0 and "prazo razoavel" in out, out)
    corpo2 = BODY.replace("### 3.", "2.2.2. Segundo ato no Anexo 1.\n### 3.")
    tab2 = TAB + "2.2.2\t1\t8\t31.2.b: acesso ao recurso negado pela secretaria do tribunal\tPrazo\t2.3.1\t5.1.1\n"
    rc, out = confere(body=corpo2, tab=tab2)
    espera("X2 dois ramos de prazo (esgotamento e excecao) convivem", rc == 0, out)
    rc, out = confere(tab=TAB.replace("Processo 5, 01/03/2025", "31.2.c"))
    espera("X2b excecao sem os fatos reprova", rc == 1 and "excecao ao esgotamento" in out, out)

    # ---- indice dos anexos
    put(p, BODY)
    f, ix = a / "Anexo_01_certidao.txt", a / "INDICE_anexos.md"
    put(f, "Certidão original")
    rc, out = run("indice_anexos", a, p)
    espera("C4 indice novo sem origem e apontado", rc == 1 and "sem origem" in out, out)
    s = get(ix)
    s = re.sub("Origem: .*", "Origem: evento 71", s)
    s = re.sub("Data do documento: .*", "Data do documento: 01/02/2025", s)
    s = re.sub("Estado: .*", "Estado: completo", s)
    put(ix, s)
    rc, out = run("indice_anexos", a, p)
    espera("C5 origem, data e estado preenchidos passam", rc == 0, out)
    put(f, "Outro documento, sem relação com a certidão")
    rc, out = run("indice_anexos", a, p)
    espera("I1 arquivo trocado invalida a conferencia", rc == 1 and "o arquivo mudou" in out and "revalidar" in get(ix) and "Estado: completo" not in get(ix), out)
    put(ix, get(ix).replace(re.search("Origem: .*", get(ix)).group(0), "Origem: evento 71")
        .replace(re.search("Data do documento: .*", get(ix)).group(0), "Data do documento: 01/02/2025")
        .replace(re.search("Estado: .*", get(ix)).group(0), "Estado: **[falta página]**"))
    rc, out = run("indice_anexos", a, p)
    espera("I2 estado pendente e apontado", rc == 1 and "estado pendente" in out, out)
    put(ix, get(ix).replace("Origem: evento 71", "Origem: ").replace("**[falta página]**", "completo"))
    rc, out = run("indice_anexos", a, p)
    espera("I3 origem vazia e apontada", rc == 1 and "sem origem" in out, out)
    put(ix, get(ix).replace("Origem: ", "Origem: evento 71"))
    put(a / "sigiloso_fora_do_padrao.txt", "Fictício")
    rc, out = run("indice_anexos", a, p)
    espera("I4 arquivo fora do padrao e listado", rc == 1 and "fora do padrao" in out, out)
    (a / "sigiloso_fora_do_padrao.txt").unlink()
    put(f, "")
    rc, out = run("indice_anexos", a, p)
    espera("I5 anexo vazio e apontado", rc == 1 and "vazio" in out, out)
    put(f, "Certidão original")
    put(a / "Anexo_1_outra_certidao.txt", "duplicado")
    antes = get(ix)
    rc, out = run("indice_anexos", a, p)
    espera("X3 dois anexos com o mesmo numero: indice nao e gravado", rc == 1 and "NAO gravado" in out and get(ix) == antes, out)
    (a / "Anexo_1_outra_certidao.txt").unlink()
    rc, out = run("indice_anexos", a, p, "--limite")
    espera("I6 opcao desconhecida no indice e rejeitada", rc == 2, out)

    # ---- renumerador
    put(p, BODY.replace("2.2.1.", "2.2.2.").replace("Ato documentado", "Ver § 2.2.1. Ato documentado"))
    put(q, TAB.replace("2.2.1", "2.2.2"))
    antes_p, antes_q = get(p), get(q)
    rc, out = run("renumerar", p, q, "--gravar")
    espera("R1 remissao orfa no texto: nada e gravado", rc == 1 and get(p) == antes_p and get(q) == antes_q, out)
    put(p, BODY.replace("2.2.1.", "2.2.2."))
    put(q, TAB)
    antes_p, antes_q = get(p), get(q)
    rc, out = run("renumerar", p, q, "--gravar")
    espera("R2 remissao orfa no quadro: nada e gravado", rc == 1 and "quadro" in out and get(p) == antes_p and get(q) == antes_q, out)
    put(p, BODY.replace("2.2.1.", "2.2.2.").replace("Ato documentado", "“Ver § 2.2.9.” Ato documentado"))
    put(q, TAB.replace("2.2.1", "2.2.2"))
    rc, out = run("renumerar", p, q, "--gravar")
    espera("R3 citacao entre aspas fica intacta", rc == 0 and "“Ver § 2.2.9.”" in get(p) and get(p).count("2.2.1.") == 1, out)
    put(p, BODY.replace("2.2.1.", "2.2.2."))
    put(q, TAB.replace("2.2.1", "2.2.2"))
    rc, out = run("renumerar", p, q, "--gravar")
    rc2, out2 = confere(body=get(p), tab=get(q))
    espera("C6 renumeracao regular preserva o vinculo", rc == 0 and rc2 == 0 and "2.2.1\t" in get(q), out + out2)
    rc, out = run("renumerar", p, "--simular")
    espera("R4 opcao desconhecida no renumerador e rejeitada", rc == 2, out)

    # ---- X4 falha simulada entre as duas gravacoes
    put(p, BODY.replace("2.2.1.", "2.2.2."))
    put(q, TAB.replace("2.2.1", "2.2.2"))
    antes_p, antes_q = get(p), get(q)
    real = os.replace
    chamadas = {"n": 0}

    def replace_que_falha(src, dst):
        chamadas["n"] += 1
        if chamadas["n"] == 2:
            raise OSError("falha simulada na segunda gravacao")
        return real(src, dst)

    os.replace = replace_que_falha
    argv = sys.argv
    sys.argv = [str(PROG["renumerar"]), str(p), str(q), "--gravar"]
    try:
        runpy.run_path(str(PROG["renumerar"]), run_name="__main__")
        saiu = None
    except SystemExit as e:
        saiu = e.code
    finally:
        os.replace = real
        sys.argv = argv
    sobras = [x.name for x in t.iterdir() if ".tmp_" in x.name]
    espera("X4 falha na segunda gravacao desfaz a primeira", get(p) == antes_p and get(q) == antes_q and not sobras and saiu not in (0, None), "saida=%r sobras=%r" % (saiu, sobras))

print("\n%d falha(s)" % len(falhas))
sys.exit(1 if falhas else 0)
