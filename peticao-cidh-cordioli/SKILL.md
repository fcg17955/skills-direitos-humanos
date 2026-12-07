---
name: peticao-cidh-cordioli
description: Método para apurar, redigir, conferir e enviar petição individual à Comissão Interamericana de Direitos Humanos (CIDH/OEA) contra um Estado, do levantamento da prova ao Portal e à fase posterior. Acionar em denúncia de violação de direitos humanos à CIDH, petição à OEA, Convenção Americana, esgotamento dos recursos internos, prazo de seis meses, quarta instância, duplicação com a ONU, formulário do Portal da CIDH, anexos da petição, objeções do Estado, revisão adversarial. Não serve à comunicação ao Comitê de Direitos Humanos da ONU, que tem regras próprias.
license: CC-BY-4.0
compatibility: Python 3 para os programas da pasta scripts; PyMuPDF, opcional, para contar as páginas dos anexos.
metadata:
  author: Fernando Cordioli Garcia
  version: "1.0.1"
---

# Petição individual à Comissão Interamericana de Direitos Humanos: método

> **Aviso.** Esta skill pressupõe a leitura integral dos autos internos, antes de qualquer diagnóstico ou linha da petição, e a conferência do texto pela vítima e por quem a representa antes do envio. Ela orienta o método de trabalho, não substitui o advogado, não garante resultado e não dispensa conferir, na fonte oficial e na data do uso, cada artigo, cada precedente e cada campo do Portal, porque as normas, a jurisprudência e o formulário mudam depois da última leitura registrada aqui.

Autor: Fernando Cordioli Garcia; licença Creative Commons Atribuição 4.0 Internacional (arquivo LICENSE do repositório). A ortografia dos arquivos é a anterior ao Acordo Ortográfico de 1990 (idéia, seqüência, argüição); a petição pode seguir a ortografia que o signatário adotar.

Esta skill é método: serve a qualquer denúncia contra Estado parte da Convenção Americana sobre Direitos Humanos. Os fatos, os nomes e as decisões de cada caso ficam no arquivo de estado do projeto do caso, nunca aqui.

A petição à Comissão Interamericana de Direitos Humanos — CIDH não é recurso contra a última decisão interna. Ela denuncia atos do Estado que violam direitos da Convenção e que os recursos internos não repararam. Quem a lê primeiro é a Secretaria Executiva, que confere requisitos antes de qualquer argumento; por isso a prova da admissibilidade vem antes do mérito, no trabalho e no texto.

## 1. Antes de tudo, delimita-se o caso e registra-se o que a vítima decidiu

Antes de apurar ou escrever, o arquivo de estado do caso diz: quais atos do Estado se denunciam, com data e autoridade; qual é o centro da petição, em uma frase; o que não se pede, por estar fora do prazo ou por ser de outro órgão internacional; quem assina e por qual conta se envia. Cada decisão da vítima entra em lista numerada, com a data, e não volta a ela como pergunta. O que parecer errado diz-se em uma frase, e o trabalho segue com o decidido.

O instrumento que liga as quatro fases é o **quadro do caso** (`quadro.tsv`), com uma linha por fato denunciado e as colunas: parágrafo do relato, anexos que o provam, artigos da Convenção, via interna que o esgotou, objeção prevista do Estado, parágrafo que a responde e pedidos que dele decorrem. Fato sem linha completa não está pronto para a petição. Formato em `references/redacao-pelo-formulario.md`.

## 2. As quatro fases, na ordem

| Fase | O que se faz | Arquivo |
|---|---|---|
| A. Prova | autos internos inteiros, sistemas e registros oficiais, acesso à informação, comparação com casos iguais, medição do tribunal, imprensa, áudio e vídeo, testemunhas, custódia e índice de anexos | `references/apuracao-da-prova.md` |
| B. Admissibilidade | fontes, estudo de quem lê, requisitos do art. 28 do Regulamento, competência, esgotamento, prazo, duplicação | `references/admissibilidade.md` |
| C. Redação | petição no molde do formulário, campo por campo; grau de prova; dano e pedidos; objeções do Estado respondidas no texto | `references/redacao-pelo-formulario.md` e `references/objecoes-do-estado.md` |
| D. Envio e depois | leitura e medição do Portal, pacote ao advogado, revisão final, envio, fases posteriores | `references/portal-envio-e-depois.md` |

Lê-se o arquivo da fase antes de trabalhar nela. A fase C não começa enquanto a B não tiver, para cada ato denunciado, a via que o esgotou e a data da notificação da decisão final.

## 3. Regras que valem em todas as fases

1. **Só fonte primária entra na petição:** autos, diário oficial, sistema do tribunal, registro público. Fonte secundária é pista para chegar à primária.
2. **Documento lê-se inteiro antes de se afirmar o que ele diz,** e anexo vai integral, nunca em trecho.
3. **Três graus de afirmação, sem mistura.** Fato com documento juntado diz-se provado, com o anexo ao lado. Dedução diz-se como dedução da própria petição ("deduz-se"), com os fatos de que parte. Hipótese sobre o que se passou fora dos autos nunca se escreve como fato.
4. **A norma citada é a que vigorava no dia do ato.** Confere-se a data de cada lei, resolução, provimento ou calendário antes de citá-lo.
5. **Cada direito alegado passou por um recurso interno.** O que não foi levado a juiz interno entra como prova de continuidade, sem pedido próprio.
6. **A petição fala na voz de quem se queixa,** não na de terceiro que relata com reserva: os fatos se afirmam, sem "a vítima sustenta", "segundo a vítima" nem "teria sido". Ficam, porque são condição de admissão e não concessão: a recusa de pedir reexame como quarta instância, a falta de pedido próprio pelos fatos fora do prazo e a reserva do que pertence a outro órgão internacional.
7. **O formulário do Portal prevalece** sobre qualquer modelo de petição: o texto se organiza pelas seções e campos dele.
8. **Pendência vai entre colchetes, em negrito,** no ponto do texto a que pertence, e sai antes do envio; o que não foi obtido sai sem deixar afirmação no lugar.
9. **Nada se envia, nem ao advogado nem ao Portal, sem ordem expressa da vítima para aquele envio.**

## 4. O que esta skill não rege

Ela não ensina a extrair texto de autos, a transcrever gravação, a acompanhar diário oficial nem a rever a língua do texto. Quem dispõe de skill ou ferramenta própria para essas tarefas usa-a; quem não dispõe segue as regras mínimas que cada arquivo de fase traz. Os recursos internos ao tribunal constitucional, que costumam ser a última via antes da petição, têm método próprio nas skills `recurso-extraordinario-stf-cordioli` e `agravo-re-stf-cordioli`, do mesmo autor.

## 5. Programas

Os três ficam em `scripts/` e apontam onde reler; não decidem.

- `conferir_peticao.py <peticao.md> [quadro.tsv] [--envio]`: numeração dos parágrafos, anexo citado sem estar no rol e anexo no rol sem citação, artigo da Convenção alegado sem fato no quadro, pedido sem fato no quadro, objeção sem resposta, sigla usada antes de definida, tamanho de cada campo e pendências abertas. Com `--envio`, pendência aberta reprova.
- `indice_anexos.py <pasta> [peticao.md]`: gera o índice dos anexos com páginas, tamanho e SHA-256, acusa arquivo acima do limite e diferença entre a pasta e o rol.
- `renumerar.py <peticao.md> [quadro.tsv]`: renumera os parágrafos de cada campo em seqüência e corrige as remissões no texto e no quadro.

## 6. O que esta skill ainda não experimentou

As medidas cautelares e as fases posteriores ao envio (pedido de informação da Secretaria, resposta do Estado, mérito, solução amistosa, Corte) estão descritas só pelo Regulamento, sem caso vivido. Ao chegar a elas, relê-se o Regulamento em vigor e atualiza-se o arquivo da fase D com o que o caso ensinar.
