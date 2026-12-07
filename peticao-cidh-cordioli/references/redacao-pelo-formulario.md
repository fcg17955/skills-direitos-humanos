# Fase C: a petição é escrita no molde do formulário do Portal, campo por campo

## 1. O arquivo-fonte espelha o formulário, para que cada texto tenha um só lugar

A fonte é um arquivo markdown. Cada seção do formulário é um título de segundo nível (`## Seção 2: fatos denunciados`), e cada campo, um título de terceiro nível com a ordem do campo na seção e o rótulo que o Portal lhe dá (`### 2. Relato dos fatos`). Cada parágrafo começa pelo seu número, em algarismos arábicos: seção, campo e ordem no campo (`2.2.5.`). Não há parágrafo zero, sufixo de letra nem algarismo romano; parágrafo novo renumera os seguintes e as remissões (`scripts/renumerar.py`). A remissão interna escreve-se `§ 2.2.5`.

Três marcas não vão ao Portal. A linha que começa por `:::` é orientação ao advogado que assina (modo de usar, resposta de pergunta de escolha, aviso); no arquivo final vai em caixa de linha fina. O trecho entre colchetes em negrito (`**[juntar a certidão de trânsito]**`) é o que falta obter. O subtítulo de quarto nível só ajuda a leitura do relato.

O texto que o advogado lê não cita número de versão, histórico de trabalho nem documento que ele não tem.

## 2. O formulário tem cinco seções, e nenhuma delas é de pedidos

A descrição abaixo vem de uma leitura do formulário por dentro. O Portal muda; por isso o formulário lê-se de novo em cada petição (fase D), e a leitura nova prevalece.

1. **Vítima e parte peticionária:** um perfil por vítima; se quem preenche entra como parte peticionária; outras partes peticionárias; pedido de reserva de identidade, com justificativa; petição ou medida cautelar anterior sobre os mesmos fatos. A reserva que o Regulamento prevê alcança a identidade de quem peticiona diante do Estado (art. 28.2); como a Comissão transmite ao Estado as partes pertinentes da petição (art. 30.2), a vítima é, em regra, conhecida do Estado. Antes de marcar a reserva, lê-se a explicação que o próprio Portal dá do alcance dela e explica-se esse alcance a quem peticiona; a proteção de dado de terceiro em risco dentro dos anexos é outra questão, tratada na fase A (`references/apuracao-da-prova.md`, §§ 8 e 9).
2. **Fatos denunciados:** Estado; relato dos fatos, completo e em ordem cronológica, com lugar, data e circunstâncias; autoridades tidas por responsáveis; direitos violados.
3. **Recursos judiciais:** ações tentadas; opções de exceção ao esgotamento, com campo de motivos; investigação judicial (se houve, quando começou, quando terminou, com que resultado); data da notificação da última decisão.
4. **Provas:** anexos, cada um com arquivo, descrição e data; testemunhas, com pedido de sigilo quando houver.
5. **Outras denúncias:** se os fatos foram levados a outro órgão internacional; campo livre de informações adicionais; envio.

Como não há campo de pedidos, eles vão no campo de informações adicionais, que recebe, nesta ordem: o resumo de admissibilidade (competência, duplicação, caracterização, esgotamento, prazo); a qualificação da vítima; a designação do representante; o estado de outro procedimento internacional; e os pedidos.

## 3. O relato dos fatos narra em ordem cronológica, para leitor que não conhece o país

O leitor é funcionário estrangeiro, que não conhece as instituições, as siglas nem o direito do Estado denunciado. Cada órgão, cargo, espécie de recurso e norma explica-se na primeira menção; cada pessoa tem um só nome no texto inteiro, com o cargo. O relato abre com um quadro cronológico curto e segue a ordem dos fatos. Cada fato traz o agente com cargo e nome, o ato pelo nome que a lei lhe dá, a data e o anexo que o prova. O ato é qualificado pelo que os fatos sustentam, e não só descrito; qualificativo sem fato ao lado sai.

Quando a petição enfrenta decisão interna que disse o contrário, transcreve a frase inteira da decisão, inclusive a ressalva que a enfraquece ou a reforça, e só então a contesta.

## 4. O campo das autoridades liga cada agente ao ato e à responsabilidade do Estado

Nomeia cada autoridade, o ato que praticou e a data. A responsabilidade do Estado não depende da intenção do agente, e alcança também o ato de particular que o Estado deixou de prevenir ou de reparar com a diligência devida (Corte Interamericana, Caso Velásquez Rodríguez contra Honduras, Série C n.º 4, §§ 172 e 173). Por isso a petição não precisa provar o motivo íntimo do agente; se o afirmar, afirma como dedução.

## 5. Cada direito violado traz o artigo, os fatos e o precedente pelo parágrafo

Um parágrafo por artigo da Convenção, com os fatos que o tocam (remissão aos parágrafos do relato) e o precedente, citado por série e parágrafo. Antes de citar, lê-se também o que o mesmo precedente tem de contrário à tese, e a petição responde. Precedentes de uso freqüente, a conferir parágrafo a parágrafo antes de cada uso:

- dever de motivar e alcance das garantias em decisões que afetam direitos: Caso Yatama contra Nicarágua, Série C n.º 127, §§ 152 e 153; Caso Apitz Barbera e outros contra Venezuela, Série C n.º 182, §§ 77 e 78 (o § 90 diz que a resposta não precisa ser detalhada a todo argumento, e o Estado o citará);
- igualdade: Apitz Barbera, § 209 (art. 24 para proteção desigual pela lei interna; art. 1.1 com o direito substantivo para discriminação em direito da Convenção);
- recurso efetivo e cumprimento de decisão: Caso Castañeda Gutman contra México, Série C n.º 184, § 100; Caso Acevedo Buendía e outros contra Peru, Série C n.º 198, §§ 69 a 72;
- direitos políticos ligados às garantias do processo: Yatama, § 229; destituição ou inabilitação de agente eleito, como sanção, só por condenação de juiz competente em processo penal: Caso Petro Urrego contra Colômbia, Série C n.º 406, § 96, reafirmado na resolução de supervisão de cumprimento de 25/11/2021, § 20; o alcance do parágrafo é essa hipótese, e não toda restrição de direito político;
- prova por indícios e presunções: Velásquez Rodríguez, § 130;
- sentido de "leis" no art. 30 da Convenção: Opinião Consultiva OC-6/86.

## 6. Os campos dos recursos internos repetem a fase B em forma de narrativa

O campo das ações tentadas conta cada via na ordem em que correu, com número do processo, órgão, decisão e data. O campo de motivos explica as opções marcadas ou, quando nenhuma se marca, diz que os recursos foram esgotados e remete ao campo anterior. O campo da investigação informa também as vias não judiciais usadas (inquérito, boletim de ocorrência, representação a órgão de controle) e o resultado de cada uma. O campo da data traz a notificação da última decisão e a conta do prazo.

## 7. O dano prova-se por espécie: existência, nexo e valor

Dano material (o que se gastou e o que se deixou de ganhar), dano imaterial e custas. Para cada um, distinguem-se três provas: a de que o dano existe, a do nexo com o ato do Estado e a do valor. A existência e o nexo podem provar-se por documento ou por indícios consistentes; o valor vem com documento ou com o critério que o sustenta; o que não tem nem um nem outro não se inventa: anota-se a lacuna. A perda de opções de vida impostas de forma arbitrária alega-se como dano ao projeto de vida, que a Corte distingue do dano emergente e do lucro cessante e reconhece quando a perda é provável, e não só possível (Caso Loayza Tamayo contra Peru, reparações, Série C n.º 42, §§ 147 a 153). Deixar de pedir valor pequeno ou sem documento é escolha de estratégia, que a vítima toma sabendo que ele pode enfraquecer o conjunto, e não requisito do art. 28.

## 8. Os pedidos vão em ordem, cada um só com a providência

A ordem é: declaração das violações, artigo por artigo; garantias de não repetição, que são o pedido coletivo; reparação à vítima; medidas de satisfação (retificação de registro público, publicação). Cada pedido diz a providência em termos que se podem cumprir e, entre parênteses, a base. Explicação e fundamento ficam nos campos dos fatos e dos direitos. Não se pede norma nova quando a lei interna já garante o direito: pede-se o cumprimento dela. A fase na Comissão prepara o envio à Corte, que é quem condena; os pedidos já se escrevem na forma das reparações que a Corte ordena (Convenção, art. 63.1). A audiência pode tratar de admissibilidade, de solução amistosa, da verificação dos fatos, do mérito ou do cumprimento de recomendações (Regulamento, art. 64.1); pede-se por escrito, pelo menos cinqüenta dias antes do período de sessões, com o objeto e os participantes (art. 64.2); nela se produz a prova testemunhal (art. 65).

## 9. O quadro do caso confere que nada ficou solto

`quadro.tsv` é texto separado por tabulação, com cabeçalho e uma linha por fato denunciado:

| Coluna | Conteúdo |
|---|---|
| `paragrafo` | número do parágrafo do relato (`2.2.5`); nunca o de um pedido |
| `anexos` | anexos que provam o fato, separados por ponto-e-vírgula (`3; 15-B`) |
| `artigos` | artigos da Convenção que o fato toca (`8.1; 25`) |
| `via` | uma de quatro formas: o processo interno que esgotou a via, com a data da notificação da decisão final (`Processo n.º X, 10/03/2025`); a exceção ao esgotamento, com a alínea e os fatos que a sustentam (`31.2.c: investigação parada na fase preliminar desde 2004`); `contexto`, para fato sem pedido próprio; ou `pendente`, que a conferência de envio reprova |
| `objecao` | a objeção prevista do Estado, em uma frase |
| `resposta` | parágrafo da petição que a responde, nos fatos ou nos direitos, e não em um pedido |
| `pedidos` | parágrafos dos pedidos que decorrem do fato |

Cada parágrafo do relato que narra fato denunciado tem a sua linha; o parágrafo que só apresenta ou resume, sem fato novo, não precisa dela, embora a conferência o aponte para releitura. `scripts/conferir_peticao.py` cruza o quadro com a petição. O rol de anexos, no campo dos anexos, tem uma linha por anexo, na forma `Anexo 3. Descrição, com a data do documento`; no texto, o anexo cita-se como `Anexo 3`. O anexo que se desdobra leva letra (`Anexo 3-A`).

## 10. O arquivo final é conferido aberto, página por página

A fonte gera o arquivo que a vítima e o advogado lêem. Depois de gerado, o arquivo é aberto e olhado inteiro: títulos, numeração, caixas de orientação e rol de anexos. Cada versão entregue recebe número próprio, e a anterior não é sobrescrita. O texto que vai ao Portal é outro arquivo, a cópia limpa, sem as linhas de orientação (`conferir_peticao.py --limpa`); a conferência de envio corre sobre os bytes dessa cópia.
