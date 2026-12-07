# Skills de Direitos Humanos: petição individual à Comissão Interamericana de Direitos Humanos

Uma skill para o trabalho de denunciar um Estado à Comissão Interamericana de Direitos Humanos — CIDH, órgão da Organização dos Estados Americanos — OEA. Skill é uma pasta de instruções que um assistente de inteligência artificial lê antes de executar uma tarefa; esta segue o formato aberto Agent Skills (https://agentskills.io/specification), de modo que serve ao Claude e aos demais assistentes que adotam o formato.

## Aviso

A skill pressupõe a leitura integral dos autos internos, antes de qualquer diagnóstico ou linha da petição, e a conferência do texto pela vítima e por quem a representa antes do envio. Ela orienta o método de trabalho, não substitui o advogado, não garante resultado e não dispensa conferir, na fonte oficial e na data do uso, cada artigo, cada precedente e cada campo do Portal da CIDH, porque as normas, a jurisprudência e o formulário mudam depois da última leitura registrada nela.

## A skill

`peticao-cidh-cordioli` rege a petição individual do começo ao fim, em quatro fases. Na primeira, apura-se a prova: os autos internos inteiros, os registros oficiais, os pedidos de acesso à informação, a comparação com casos iguais, a imprensa, as gravações, as testemunhas e o índice dos anexos, com a origem e a impressão digital de cada arquivo. Na segunda, prova-se a admissão: os nove requisitos do art. 28 do Regulamento da CIDH, a competência, o esgotamento dos recursos internos ato por ato, o prazo de seis meses e a ausência de duplicação com outro órgão internacional. Na terceira, redige-se a petição no molde do formulário do Portal da CIDH, campo por campo, com as objeções previsíveis do Estado já respondidas no texto. Na quarta, lê-se e mede-se o Portal, monta-se o pacote para quem assina, faz-se a revisão final e envia-se; as etapas posteriores ao envio estão descritas pelo Regulamento.

O centro do método é o quadro do caso: uma linha por fato denunciado, que o liga à prova, ao artigo da Convenção Americana sobre Direitos Humanos, ao recurso interno que o esgotou, à objeção que o Estado fará e ao pedido. Fato sem linha completa não entra na petição.

O SKILL.md traz o método e remete aos arquivos da pasta `references`, que o assistente lê só quando a fase pede, e à pasta `scripts`, com três programas. Eles apontam onde reler e não decidem. Requerem Python 3; a contagem de páginas dos anexos usa a biblioteca PyMuPDF, se estiver instalada.

```
python scripts/conferir_peticao.py peticao.md quadro.tsv --envio
python scripts/indice_anexos.py pasta_dos_anexos peticao.md
python scripts/renumerar.py peticao.md quadro.tsv --gravar
```

O primeiro acusa anexo citado sem estar no rol, pedido e artigo sem fato no quadro, objeção sem resposta, sigla usada antes de definida, campo acima do limite e pendência aberta. O segundo gera o índice dos anexos e compara a pasta com o rol. O terceiro renumera os parágrafos de cada campo e corrige as remissões.

A skill não serve à comunicação ao Comitê de Direitos Humanos da Organização das Nações Unidas, que tem regras próprias.

## Sigilo dos autos

Os três programas rodam só no computador de quem os usa: lêem e gravam arquivos da pasta indicada na linha de comando, não se conectam à internet e não enviam a ninguém o texto da petição, o quadro do caso nem os anexos. O que o assistente de inteligência artificial faz com os autos que recebe depende do serviço contratado e da configuração da conta, e não desta skill; quem trabalha com processo sob Segredo de Justiça confere essas condições antes de entregar os autos ao assistente.

## Ensaio dos programas

O ensaio `tests/teste_regressao.py` roda os três programas sobre um caso fictício, em trinta conferências: a petição coerente, que passa, e os defeitos que cada programa acusa. O autor roda o ensaio a cada alteração dos programas, e quem os instala pode repeti-lo:

```
python tests/teste_regressao.py peticao-cidh-cordioli/scripts
```

## Versões

O arquivo `CHANGELOG.md` registra, por versão, a data, o que mudou na skill e nos programas e a data em que as fontes foram relidas.

## Como instalar

No Claude Code, registra-se este repositório como catálogo de pacotes (*marketplace*, no vocabulário do programa) e instala-se o pacote da skill:

```
/plugin marketplace add fcg17955/skills-direitos-humanos
/plugin install peticao-cidh@skills-direitos-humanos
```

Sem o catálogo, basta copiar a pasta `peticao-cidh-cordioli` para `~/.claude/skills/`.

No aplicativo do Claude (claude.ai e aplicativo de computador), compacta-se a pasta em arquivo `.zip`, com o `SKILL.md` dentro da pasta, e envia-se o arquivo pela página de envio da conta, https://claude.ai/plugins/new/upload; a execução de código precisa estar ligada na conta. O passo a passo oficial está em https://support.claude.com/en/articles/12512180-using-skills-in-claude.

Pela API do Claude, envia-se a pasta pelo serviço `/v1/skills`, e a requisição lista a skill em `container.skills`, com a ferramenta de execução de código ligada, conforme https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview.

Em outro assistente compatível com o formato Agent Skills, copia-se a pasta para o diretório de skills que o assistente indicar.

## Fontes, datas e ortografia

Os artigos do Regulamento da CIDH foram lidos em 07/12/2026 em https://www.oas.org/en/iachr/mandate/basics/rulesiachr.asp. Os parágrafos das sentenças da Corte Interamericana de Direitos Humanos citados na skill foram conferidos em 03/12/2026 em reproduções integrais de instituições, porque o sítio da Corte recusava o acesso automático; quem usa a skill confere de novo cada parágrafo antes de citá-lo. A descrição do formulário do Portal vem de leitura feita em dezembro de 2026. A skill cita normas e decisões e não as reproduz. A ortografia é a anterior ao Acordo Ortográfico de 1990 (idéia, seqüência, argüição).

## Elaboração

A skill foi redigida com o Claude, assistente de inteligência artificial da Anthropic, no aplicativo Claude; os registros de trabalho mostram os modelos Claude Opus 5.5 e Claude Fable 5.2. O método foi tirado da preparação de uma petição real à CIDH, e os fatos desse caso não constam da skill. O autor dirigiu, revisou e aprovou cada regra, e responde pelo conteúdo. Nenhuma outra ferramenta de inteligência artificial foi usada na redação.

## Colaboradores

Relatos de erro e propostas de alteração são bem-vindos, nas condições do arquivo `CONTRIBUTING.md`. Cada proposta aceita será creditada aqui, abaixo do autor, com o nome de quem a escreveu. Ainda não há colaboradores.

## Sobre o autor

Fernando Cordioli Garcia é bacharel em Direito pela Universidade do Planalto Catarinense (2003), especialista em Direito Material e Processual Civil e em Direito e Gestão Judiciária para Magistrados. Foi advogado, inscrito na OAB/SC sob o n.º 19.604, de 2004 a 2007, e Juiz de Direito do Tribunal de Justiça de Santa Catarina de 2007 a 2016. Pesquisa Direitos Humanos e a Lei Orgânica da Magistratura Nacional. É autor também das skills de recurso extraordinário e de agravo em recurso extraordinário ao Supremo Tribunal Federal, publicadas em https://github.com/fcg17955/skills-recursos-stf.

Currículo Lattes: https://lattes.cnpq.br/9630173863817943
ORCID: https://orcid.org/0009-0005-8207-3581
LinkedIn: https://www.linkedin.com/in/fernando-cordioli-garcia-5a773629b/

## Licença e crédito

Copyright (c) 2026 Fernando Cordioli Garcia. Os arquivos deste repositório estão sob a licença Creative Commons Atribuição 4.0 Internacional (CC BY 4.0), cujo texto integral está no arquivo `LICENSE`. Qualquer pessoa pode copiar, distribuir e adaptar o material, inclusive para fim comercial, desde que dê o crédito ao autor, indique a licença e diga se fez alterações. Forma de crédito: "Fernando Cordioli Garcia, skill peticao-cidh-cordioli, licença CC BY 4.0", seguida do endereço https://github.com/fcg17955/skills-direitos-humanos.
