# -*- coding: utf-8 -*-
"""Ensaio de regressao dos tres programas: python teste_regressao.py caminho/da/pasta/scripts
Caso ficticio. Cada linha traz o resultado esperado; o ensaio devolve 1 se algum divergir."""
from pathlib import Path
import hashlib, subprocess, sys, tempfile
scripts = Path(sys.argv[1]).resolve()
PET = """## Seção 2
### 2.1 Fatos
2.1.1. Em 2020, o Tribunal Regional — TRX negou o recurso da vítima (Anexo 1).
2.1.2. A certidão do cartório registra o protocolo dentro do prazo (Anexo 2).
### 2.2 Direitos violados
2.2.1. O art. 8.1 da Convenção foi violado pelo ato do § 2.1.1.
2.2.2. A objeção de falta de esgotamento não procede, pelo que consta do § 2.1.2.
### 2.3 Pedidos
2.3.1. Pede-se a declaração da violação.
### 2.4 Rol dos anexos
Anexo 1: acórdão.
Anexo 2: certidão.
"""
CAB = "paragrafo\tanexos\tartigos\tvia\tobjecao\tresposta\tpedidos\n"
L1 = "2.1.1\t1\t8.1\tapelação\tfalta de esgotamento\t2.2.2\t2.3.1\n"
L2 = "2.1.2\t2\t8.1\tapelação\tquarta instância\t2.2.2\t2.3.1\n"
QUA = CAB + L1 + L2
falhas = 0
def confere(label, certo, nota=''):
    global falhas
    falhas += not certo
    print('%-4s %s %s' % (label, 'ok' if certo else 'DIVERGE', nota))
def roda(nome, *args):
    return subprocess.run([sys.executable, '-X', 'utf8', str(scripts / nome)] + [str(a) for a in args], capture_output=True, encoding='utf8')
def caso(pet=PET, qua=QUA):
    t = Path(tempfile.mkdtemp())
    (t / 'peticao.md').write_text(pet, encoding='utf8')
    if qua is not None:
        (t / 'quadro.tsv').write_text(qua, encoding='utf8')
    return t

# ---------- conferir_peticao.py
def cp(label, esperado, pet=PET, qua=QUA, flags=()):
    t = caso(pet, qua)
    r = roda('conferir_peticao.py', t / 'peticao.md', *([t / 'quadro.tsv'] if qua is not None else []), *flags)
    confere(label, r.returncode == esperado, 'saida %d esperado %d' % (r.returncode, esperado))
cp('P1', 0)                                                             # peticao e quadro coerentes
cp('P2', 1, PET.replace('(Anexo 2)', '(Anexo 7)'))                      # anexo citado e nao arrolado
cp('P3', 1, PET.replace('2.1.2. A certidão', '2.1.5. A certidão'))      # paragrafo fora da sequencia
cp('P4', 1, PET.replace('ato do § 2.1.1', 'ato do § 2.1.9'))            # remissao a paragrafo inexistente
cp('P5', 0, PET.replace('violação.', 'violação. [PENDENTE: conferir a data]'))                      # pendencia, fora do envio
cp('P6', 1, PET.replace('violação.', 'violação. [PENDENTE: conferir a data]'), flags=('--envio',))  # pendencia, no envio
cp('P7', 1, flags=('--limite', '50'))                                   # campo acima do limite
cp('P8', 1, qua=CAB + L1.replace('\t2.3.1\n', '\t\n') + L2.replace('\t2.3.1\n', '\t\n'))  # pedido sem fato no quadro
cp('P9', 1, qua=CAB + L1.replace('\t2.2.2\t', '\t\t') + L2)             # objecao sem paragrafo de resposta
cp('P10', 1, qua=CAB + L1.replace('apelação', 'contexto') + L2)         # fato de contexto com pedido proprio
cp('P11', 1, qua=CAB + L1.replace('\t1\t', '\t\t') + L2)                # fato sem anexo
cp('P12', 1, PET.replace('Anexo 2: certidão.\n', 'Anexo 2: certidão.\nAnexo 2: outra.\n'))  # anexo arrolado duas vezes
cp('P13', 0, qua=None)                                                  # sem quadro, so a estrutura

# ---------- indice_anexos.py
def pasta(nomes):
    t = caso(); a = t / 'anexos'; a.mkdir()
    for n in nomes:
        (a / n).write_text('conteudo de ' + n, encoding='utf8')
    return t, a
DOIS = ('Anexo_01_acordao.txt', 'Anexo_02_certidao.txt')
t, a = pasta(DOIS)
r = roda('indice_anexos.py', a, t / 'peticao.md')
ind = a / 'INDICE_anexos.md'
sha = hashlib.sha256((a / DOIS[0]).read_bytes()).hexdigest().upper()
confere('I1', r.returncode == 1 and ind.exists(), 'primeira geracao acusa a origem em branco')
confere('I2', sha in ind.read_text(encoding='utf8'), 'SHA-256 do indice igual ao do arquivo')
txt = ind.read_text(encoding='utf8')
for parte in txt.split('Origem: ')[1:]:
    txt = txt.replace('Origem: ' + parte.split('\n')[0], 'Origem: processo ficticio, evento 1', 1)
ind.write_text(txt, encoding='utf8')
r = roda('indice_anexos.py', a, t / 'peticao.md')
confere('I3', r.returncode == 0, 'origem anotada: saida %d esperado 0' % r.returncode)
confere('I4', ind.read_text(encoding='utf8').count('processo ficticio, evento 1') == 2, 'origem preservada na nova geracao')
confere('I5', len(list((a / '_arquivo' / 'versoes').glob('INDICE_anexos_*.md'))) >= 1, 'versao anterior guardada')
(a / DOIS[1]).unlink()
confere('I6', roda('indice_anexos.py', a, t / 'peticao.md').returncode == 1, 'anexo do rol sem arquivo')
t, a = pasta(DOIS + ('Anexo_03_sobra.txt',))
confere('I7', 'Anexo 3 tem arquivo' in roda('indice_anexos.py', a, t / 'peticao.md').stdout, 'arquivo sem linha no rol')
t, a = pasta(DOIS + ('Anexo_1_repetido.txt',))
confere('I8', 'numero repetido' in roda('indice_anexos.py', a, t / 'peticao.md').stdout, 'numero repetido')
t, a = pasta(DOIS)
confere('I9', 'acima do limite' in roda('indice_anexos.py', a, t / 'peticao.md', '--limite-mb', '0.00001').stdout, 'arquivo acima do limite')

# ---------- renumerar.py
NOVA = PET.replace('2.1.2. A certidão', '2.1.+ O recurso foi protocolado em 2019.\n2.1.2. A certidão')
t = caso(NOVA)
r = roda('renumerar.py', t / 'peticao.md', t / 'quadro.tsv')
confere('R1', r.returncode == 0 and (t / 'peticao.md').read_text(encoding='utf8') == NOVA, 'sem --gravar nada muda')
r = roda('renumerar.py', t / 'peticao.md', t / 'quadro.tsv', '--gravar')
novo = (t / 'peticao.md').read_text(encoding='utf8')
confere('R2', r.returncode == 0 and '2.1.2 O recurso' in novo and '2.1.3. A certidão' in novo, 'paragrafo novo recebe o numero definitivo')
confere('R3', 'consta do § 2.1.3.' in novo and 'ato do § 2.1.1.' in novo, 'remissoes seguem o mapa')
confere('R4', (t / 'quadro.tsv').read_text(encoding='utf8').split('\n')[2].startswith('2.1.3\t'), 'quadro segue o mapa')
confere('R5', len(list((t / '_arquivo' / 'versoes').glob('*'))) == 2, 'copias anteriores guardadas')
confere('R6', roda('conferir_peticao.py', t / 'peticao.md', t / 'quadro.tsv').returncode == 0, 'peticao renumerada passa no conferidor')
t = caso(PET.replace('ato do § 2.1.1', 'ato do § 2.1.9'))
confere('R7', roda('renumerar.py', t / 'peticao.md').returncode == 1, 'remissao sem destino')
t = caso(PET.replace('2.1.2. A certidão', '2.1.1. A certidão'))
confere('R8', roda('renumerar.py', t / 'peticao.md').returncode != 0, 'numero repetido na fonte')
print('falhas:', falhas)
sys.exit(1 if falhas else 0)
