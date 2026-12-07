---
name: peticao-cidh-cordioli
description: Método para apurar, redigir, conferir e enviar petição individual à Comissão Interamericana de Direitos Humanos (CIDH/OEA) contra um Estado, do levantamento da prova ao Portal e à fase posterior. Acionar em denúncia de violação de direitos humanos à CIDH, petição à OEA, Convenção Americana, esgotamento dos recursos internos, prazo de seis meses, quarta instância, duplicação com a ONU, formulário do Portal da CIDH, anexos da petição, objeções do Estado, revisão adversarial. Não serve à comunicação ao Comitê de Direitos Humanos da ONU, que tem regras próprias.
license: CC-BY-4.0
compatibility: Python 3 para os programas da pasta scripts; PyMuPDF, opcional, para contar as páginas dos anexos.
metadata:
  author: Fernando Cordioli Garcia
  version: "1.1.0"
---

# Petição individual à Comissão Interamericana de Direitos Humanos: método

> **Aviso.** Esta skill pressupõe duas coisas: a leitura integral dos autos internos antes de qualquer diagnóstico ou linha da petição, salvo a triagem de urgência do § 2; e, antes do envio, a conferência do texto pela vítima, ou por quem peticiona em nome dela, e por quem a representa. Ela orienta o método de trabalho, não substitui o advogado, não garante resultado e não dispensa conferir, na fonte oficial e na data do uso, cada artigo, cada precedente e cada campo do Portal, porque as normas, a jurisprudência e o formulário mudam depois da última leitura registrada aqui.

Autor: Fernando Cordioli Garcia; licença Creative Commons Atribuição 4.0 Internacional (arquivo LICENSE do repositório). A ortografia dos arquivos é a anterior ao Acordo Ortográfico de 1990 (idéia, seqüência, argüição); a petição pode seguir a ortografia que o signatário adotar.

Esta skill é método: serve a qualquer denúncia contra Estado parte da Convenção Americana sobre Direitos Humanos. Os fatos, os nomes e as decisões de cada caso ficam no arquivo de estado do projeto do caso, nunca aqui.

A petição à Comissão Interamericana de Direitos Humanos — CIDH não é recurso contra a última decisão interna. Ela denuncia atos do Estado que violam direitos da Convenção e que os recursos internos não repararam. Quem a lê primeiro é a Secretaria Executiva, que confere requisitos antes de qualquer argumento; por isso a prova da admissibilidade vem antes do mérito, no trabalho e no texto.

## 1. Antes de tudo, delimita-se o caso e registra-se o que a vítima decidiu

Antes de apurar ou escrever, o arquivo de estado do caso diz: quais atos do Estado se denunciam, com data e autoridade; qual é o centro da petição, em uma frase; o que não se pede, por estar fora do prazo ou por ser de outro órgão internacional; quem peticiona, quem assina e por qual conta se envia. Quem peticiona pode ser a própria vítima ou terceiro que peticiona em nome dela (Regulamento, art. 23); quando a vítima desapareceu, morreu ou não pode decidir, as decisões cabem a quem conduz a petição por ela, que registra a posição da vítima ou da família quando puder obtê-la. Cada decisão entra em lista numerada, com a data e o nome de quem a tomou, e não volta como pergunta. O que parecer errado diz-se em uma frase, e o trabalho segue com o decidido.

O instrumento que liga as quatro fases é o **quadro do caso** (`quadro.tsv`), com uma linha por fato denunciado e as colunas: parágrafo do relato, anexos que o provam, artigos da Convenção, via interna que o esgotou ou exceção ao esgotamento, objeção prevista do Estado, parágrafo que a responde e pedidos que dele decorrem. Fato sem linha completa não está pronto para a petição. Formato em `references/redacao-pelo-formulario.md`.

## 2. As quatro fases, na ordem

| Fase | O que se faz | Arquivo |
|---|---|---|
| A. Prova | autos internos inteiros, sistemas e registros oficiais, acesso à informação, comparação com casos iguais, medição do tribunal, imprensa, áudio e vídeo, testemunhas, custódia e índice de anexos | `references/apuracao-da-prova.md` |
| B. Admissibilidade | fontes, estudo de quem lê, requisitos do art. 28 do Regulamento, competência, esgotamento, prazo, duplicação | `references/admissibilidade.md` |
| C. Redação | petição no molde do formulário, campo por campo; grau de prova; dano e pedidos; objeções do Estado respondidas no texto | `references/redacao-pelo-formulario.md` e `references/objecoes-do-estado.md` |
| D. Envio e depois | leitura e medição do Portal, pacote ao advogado, revisão final, envio, fases posteriores | `references/portal-envio-e-depois.md` |

Lê-se o arquivo da fase antes de trabalhar nela. A fase C não começa enquanto a B não tiver, para cada fato com pedido próprio, uma de duas respostas: a via adequada que o esgotou e a notificação da decisão que encerrou essa via; ou a exceção ao esgotamento do art. 31.2 do Regulamento, com os fatos que a sustentam e a justificativa do prazo razoável do art. 32.2. A falta de decisão final não impede a redação quando a exceção tem fundamento; a incerteza sobre um marco registra-se como incerteza, sem data inventada nem prazo dado por cumprido sem prova.

**Triagem de urgência.** Se há sinal de risco grave, urgente e irreparável para pessoa determinada ou determinável, a triagem das medidas cautelares (`references/admissibilidade.md`, § 9) vem antes da leitura integral dos autos e não espera a petição, porque a cautelar pode ser pedida sem petição (Regulamento, art. 25.1). A triagem não substitui o diagnóstico de mérito, que segue as quatro fases.

## 3. Regras que valem em todas as fases

1. **Só fonte primária entra na petição:** autos, diário oficial, sistema do tribunal, registro público. Fonte secundária é pista para chegar à primária.
2. **Documento lê-se inteiro antes de se afirmar o que ele diz,** e anexo vai integral, nunca em trecho. A integridade cede em um só ponto: o dado que identifica ou localiza testemunha ou outra pessoa sob risco. Esse dado sai da cópia enviada, a retirada é declarada na página e no índice dos anexos, e o original integral fica guardado e é oferecido à Comissão com pedido de sigilo. Nada do conteúdo que prova o fato se oculta (`references/apuracao-da-prova.md`, §§ 8 e 9).
3. **Três graus de afirmação, sem mistura.** O fato que o documento juntado demonstra diz-se provado, com o anexo ao lado. O documento prova o que ele é capaz de provar: a certidão que reproduz a fala de alguém prova que a fala foi registrada; a notícia prova que algo foi publicado; a veracidade do que uma e outra relatam pede outra prova. A prova contrária que houver no acervo é enfrentada no texto. Dedução diz-se como dedução da própria petição ("deduz-se"), com os fatos de que parte. Hipótese sobre o que se passou fora dos autos nunca se escreve como fato.
4. **A norma citada é a que vigorava no dia do ato.** Confere-se a data de cada lei, resolução, provimento ou calendário antes de citá-lo.
5. **Cada direito alegado passou por um recurso interno ou está numa exceção ao esgotamento.** O que não foi levado a juiz interno nem se enquadra em exceção do art. 31.2 entra como prova de que o tratamento continuou, sem pedido próprio. Essa prova não reabre o prazo: efeito que persiste até hoje não demonstra, por si, violação continuada, que se alega só com fato e fundamento próprios.
6. **A petição fala na voz de quem se queixa,** não na de terceiro que relata com reserva: os fatos se afirmam, sem "a vítima sustenta", "segundo a vítima" nem "teria sido". Ficam, porque são condição de admissão e não concessão: a recusa de pedir reexame como quarta instância, a falta de pedido próprio pelos fatos fora do prazo e a reserva do que pertence a outro órgão internacional.
7. **O formulário do Portal prevalece** sobre qualquer modelo de petição: o texto se organiza pelas seções e campos dele.
8. **Pendência vai entre colchetes, em negrito,** no ponto do texto a que pertence, e sai antes do envio; o que não foi obtido sai sem deixar afirmação no lugar.
9. **Nada se envia, nem ao advogado nem ao Portal, sem ordem expressa da vítima para aquele envio,** ou, quando ela não pode dá-la, de quem conduz legitimamente a petição por ela. A ordem nunca se presume; a de um envio não vale para o seguinte.

## 4. O que esta skill não rege

Ela não ensina a extrair texto de autos, a transcrever gravação, a acompanhar diário oficial nem a rever a língua do texto. Quem dispõe de skill ou ferramenta própria para essas tarefas usa-a; quem não dispõe segue as regras mínimas que cada arquivo de fase traz. Os recursos internos ao tribunal constitucional, que costumam ser a última via antes da petição, têm método próprio nas skills `recurso-extraordinario-stf-cordioli` e `agravo-re-stf-cordioli`, do mesmo autor.

## 5. Programas

Os três ficam em `scripts/` e apontam onde reler; não decidem, e por isso resultado sem erro não autoriza o envio. Opção desconhecida encerra o programa sem que ele faça nada.

- `conferir_peticao.py <peticao.md> [quadro.tsv] [--envio --limite N] [--limpa SAIDA]`: numeração dos parágrafos, campo repetido, anexo citado sem estar no rol (o intervalo "Anexos 1 a 3" inclui o 2) e anexo no rol sem citação, parágrafo do relato sem linha no quadro, linha do quadro que aponta para pedido em vez de fato, via sem processo e data da notificação ou sem a exceção e os fatos que a sustentam, artigo sem fato no quadro, pedido sem fato no quadro, objeção sem resposta, sigla usada antes de definida, tamanho de cada campo e pendências abertas. A última linha diz o alcance da conferência: parcial, quando falta o quadro, ou com a cobertura do relato. `--limpa` grava a cópia sem as linhas de orientação ao advogado; `--envio` roda sobre essa cópia, exige o quadro e o limite medido no Portal, e reprova pendência, parágrafo provisório e linha de orientação.
- `indice_anexos.py <pasta> [peticao.md]`: gera o índice dos anexos com páginas, tamanho e SHA-256; acusa arquivo vazio, acima do limite, ilegível ou fora do padrão de nome, diferença entre a pasta e o rol, e origem, data do documento ou estado em branco. Número repetido impede a gravação do índice. Arquivo trocado, com SHA-256 diferente do registrado, perde a conferência anterior: a origem antiga fica registrada e o anexo volta a pendente.
- `renumerar.py <peticao.md> [quadro.tsv] [--gravar]`: renumera os parágrafos de cada campo em seqüência e corrige as remissões no texto e no quadro, sem tocar no que está entre aspas nem em linha de transcrição. Antes de gravar, confere todas as remissões contra a numeração atual; havendo remissão sem destino, no texto ou no quadro, não grava nada. Grava os dois arquivos juntos e, se a segunda gravação falhar, desfaz a primeira.

O teste de regressão dos três acompanha o repositório público da skill (`tests/teste_regressao.py`) e roda antes de qualquer mudança neles ser publicada.

## 6. O que esta skill ainda não experimentou

As medidas cautelares e as fases posteriores ao envio (pedido de informação da Secretaria, resposta do Estado, mérito, solução amistosa, Corte) estão descritas só pelo Regulamento, sem caso vivido. Ao chegar a elas, relê-se o Regulamento em vigor e atualiza-se o arquivo da fase D com o que o caso ensinar.
