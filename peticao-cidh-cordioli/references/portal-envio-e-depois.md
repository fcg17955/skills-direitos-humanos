# Fase D: o Portal é lido e medido antes do envio, e o envio só sai com ordem expressa

## 1. A petição apresenta-se pelo Portal, que dá comprovante e número

O Regulamento não impõe formulário, mas a Comissão indica o Portal do Sistema Individual de Petições como canal (https://www.oas.org/ipsp/default.aspx?lang=pt). O envio por ele gera aviso de recebimento e, depois, número de registro, que provam a data. O correio postal e o eletrônico não dão comprovante automático. A denúncia e os documentos enviam-se uma só vez, por uma só via.

## 2. O formulário é lido por dentro e medido com texto de teste

O formulário só abre depois do acesso com conta. Lê-se cada seção, cada campo e cada rótulo, e a descrição grava-se na pasta do caso; a fonte da petição ajusta-se a ela. O que se mede:

- o limite de cada campo de texto longo, colando texto de teste do tamanho da petição, com acentos, aspas e travessões, e conferindo que o campo o devolve inteiro depois de salvo;
- a ordem em que o Portal aceita gravar (em uma medição, a seção dos fatos só gravou depois de escolhido o Estado);
- o limite de tamanho de arquivo dos anexos, que a ajuda do Portal e a página de perguntas freqüentes já informaram com valores diferentes; adota-se o menor;
- os campos obrigatórios, inclusive os que parecem dispensáveis.

A leitura e o teste criam rascunhos na conta usada. Cada rascunho anota-se com o número e o que contém, e não se apaga sem ordem.

## 3. A conta de quem envia decide-se antes do preenchimento

Só acompanha a petição pelo Portal quem figura nela como parte peticionária. Decide-se com a vítima, ou com quem peticiona por ela, se o envio sai da conta de quem peticiona ou da conta do advogado, que a petição designa como representante. A senha é digitada pelo titular da conta; quem preenche não a recebe.

## 4. O pacote ao escritório do advogado basta-se a si mesmo

O pacote traz: a petição no arquivo final e na fonte; o índice dos anexos; os anexos, um arquivo por anexo; a descrição do formulário; e as instruções de preenchimento, que dizem que texto vai em cada campo, que resposta se dá a cada pergunta de escolha, que descrição e que data acompanham cada anexo, o que se preenche só no dia e o que ainda falta. As instruções mandam salvar a cada seção, conferir que o texto salvo voltou inteiro e, se um campo recusar o texto por tamanho, não cortar: avisar a vítima e o advogado, que decidem o corte. Nada no pacote remete a documento que o escritório não recebeu.

## 5. A revisão final são seis leituras do texto inteiro, uma de cada vez

1. **A de quem nada sabe do caso:** lê-se na ordem em que a Secretaria lerá, sem recorrer ao que o redator sabe; cada termo, sigla, pessoa, órgão ou fato usado antes de explicado corrige-se na primeira menção. Sempre que possível, faz essa leitura quem recebe só o texto.
2. **A de quem decide:** ao fim, o leitor sabe o que aconteceu, por que viola a Convenção e o que se pede; cada alegação tem a prova ao lado.
3. **A do adversário:** a revisão adversarial de `references/objecoes-do-estado.md`.
4. **A da língua:** ortografia, concordância, regência, pontuação e clareza de cada período.
5. **A dos programas:** `scripts/conferir_peticao.py --limpa`, para gerar a cópia que vai ao Portal; `scripts/conferir_peticao.py` sobre essa cópia, com o quadro, `--envio` e o `--limite` medido no Portal; e `scripts/indice_anexos.py`. Cada apontamento é relido na frase inteira; a linha de alcance que o conferidor imprime diz se a conferência foi parcial.
6. **A da entrega:** o arquivo final e cada anexo abertos e olhados.

O que uma leitura acusa corrige-se antes de começar a seguinte. Quem revisa diz à vítima quais leituras rodaram e sobre que partes; a parte não lida é dita na mesma frase.

## 6. No dia do envio

1. Entra a data do protocolo no campo do prazo, e com ela se refaz a conta de cada ramo: os seis meses de cada via esgotada e, havendo exceção ao esgotamento, a justificativa do prazo razoável.
2. Completa-se a qualificação nos perfis.
3. Confere-se o estado de qualquer outro procedimento internacional e atualiza-se o parágrafo que o declara.
4. Saem os trechos de pendência e as linhas de orientação ao advogado.
5. O botão de envio só se aperta com ordem expressa da vítima para aquele envio, ou, quando ela não pode dá-la, de quem conduz legitimamente a petição por ela.
6. Guardam-se o comprovante e o número, e anota-se a data no arquivo de estado do caso.

## 7. Depois do envio: descrito só pelo Regulamento, sem caso vivido

O que segue vem do texto do Regulamento. Ao chegar a cada etapa, relê-se o artigo em vigor.

- **Estudo inicial.** A Secretaria registra a petição, acusa o recebimento e pode pedir que se completem requisitos (arts. 26 e 29). Resposta a pedido de informação dá-se no prazo fixado e pelo mesmo Portal.
- **Admissibilidade.** Aberta a tramitação, o Estado tem três meses para responder, prorrogáveis até o limite de quatro meses contados do primeiro pedido (art. 30). A resposta do Estado confronta-se com o catálogo de objeções, e a réplica responde só ao que ele trouxe de novo, com documento.
- **Decisão.** O informe de admissibilidade é público e transforma a petição em caso (art. 36).
- **Mérito.** A parte peticionária tem quatro meses para observações adicionais, e o Estado, outros quatro (art. 37). Presumem-se verdadeiros os fatos alegados na petição cujas partes pertinentes foram transmitidas ao Estado, se ele não der informação que os conteste no prazo do art. 37 e se outros elementos não levarem a conclusão diversa (art. 38); a presunção não nasce da primeira comunicação nem do simples silêncio. A audiência, que também pode tratar de admissibilidade e de solução amistosa, pede-se por escrito, com o objeto e os participantes, pelo menos cinqüenta dias antes do período de sessões (art. 64); nela se produz a prova testemunhal (art. 65).
- **Solução amistosa.** Pode ser proposta em qualquer etapa e depende do consentimento das partes (art. 40). A proposta do Estado leva-se à vítima, que decide.
- **Informe de mérito e Corte.** Constatada a violação, a Comissão envia ao Estado informe preliminar com recomendações e prazo (art. 44.2). Se o Estado reconheceu a jurisdição contenciosa da Corte (Convenção, art. 62), a parte peticionária tem um mês para dizer se quer o caso na Corte e, querendo, apresenta a posição da vítima ou da família, quando diferente da sua, as razões da remessa e as pretensões de reparação e custas (art. 44.3). Não cumpridas as recomendações, o caso vai à Corte, salvo decisão fundamentada da maioria absoluta da Comissão, que pesa a posição de quem peticiona, a natureza e a gravidade da violação, a necessidade de desenvolver a jurisprudência e o efeito da decisão nos Estados (art. 45). O Estado pode pedir a suspensão do prazo de remessa, se mostrar disposição e meios de cumprir as recomendações (art. 46); sem solução nem remessa em três meses, a Comissão pode publicar informe final (art. 47).
