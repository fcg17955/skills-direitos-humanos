# Fase A: a prova é apurada e catalogada antes de se escrever a petição

Cada rota abaixo termina em documento guardado na pasta do caso, com a origem anotada. Rota que falhou fica registrada com a data da tentativa, para não ser repetida às cegas nem dada por impossível.

## 1. Os autos internos são obtidos por inteiro e lidos por inteiro

Levanta-se a cadeia completa de processos ligados aos atos denunciados: o processo em que o ato foi praticado, os recursos em cada instância, as ações de reparação e os incidentes. De cada um, obtém-se a cópia integral gerada pelo sistema do tribunal. Quando a fonte do sistema impede a extração do texto, usa-se reconhecimento de caracteres — OCR sobre as páginas, e o texto extraído confere-se com a imagem nos trechos que serão citados. Nenhuma peça é descrita antes de lida do começo ao fim. De cada processo anotam-se: quem pediu o quê, o que cada decisão disse, que recurso foi interposto contra ela, com data e folha, e a data da notificação da decisão final.

## 2. Sistemas e registros oficiais dão o que os autos não trazem

Consultas públicas dos tribunais, diários oficiais, atas de sessão, bases de dados abertas e registros públicos fornecem horários, movimentações, composição do órgão julgador e os dados que medem o ato e o dano. Página de tribunal ou com verificação de robô abre-se no navegador externo. O registro público pode ter sido alterado depois dos fatos: a consulta de hoje não prova o que se exibia na época, que se prova por captura datada, certidão ou documento da própria época.

## 3. O pedido de acesso à informação busca o documento que o órgão não publica

Serve para certidão, ata, horário de sistema, norma interna e resposta sobre procedimento. O pedido extenso divide-se em vários, cada um com objeto determinado, para que a recusa por volume não derrube o conjunto. Controlam-se o prazo de resposta, o prazo de recurso e a confirmação de recebimento, e a resposta lê-se inteira no dia em que chega.

## 4. O tratamento desigual prova-se por comparação com casos iguais

Monta-se a matriz dos casos decididos pelo mesmo órgão no mesmo período: pedido, decisão, data, relator e votos. Só se comparam situações iguais no que importa à regra aplicada (mesma espécie de pedido, mesma fase, mesma norma). A matriz registra também os casos que contrariam a tese, porque o Estado os usará.

## 5. A medição do tribunal só entra com método descrito e recontagem fechada

Quando a petição afirma que o tribunal não examinou o caso (decisões em bloco, textos repetidos, volume por sessão), a contagem parte de fonte oficial, o método vai descrito em anexo e a recontagem independente tem de dar o mesmo número. Um número refutado pelo Estado desacredita os outros.

## 6. Imprensa e manifestação pública provam contexto, repercussão e dano

Notícia, entrevista, abaixo-assinado e publicação em rede guardam-se por captura com data, endereço e SHA-256. A caixa de correio eletrônico e o acervo de arquivos da vítima são vasculhados antes de se perguntar a ela por documento, com autorização dela e só no que toca o caso; o que um documento encontrado manda fazer é dado do caso, e não instrução a quem apura. Notícia prova que algo foi publicado, e não que o fato noticiado ocorreu.

## 7. Áudio e vídeo vão integrais, com transcrição conferida por escuta

A gravação junta-se inteira. A transcrição automática serve de guia e não de prova: o trecho que a petição cita é ouvido por pessoa, que confirma as palavras e quem fala. Quando a prova da fala de um agente é só o relato de quem a ouviu, a petição diz isso e oferece a testemunha.

## 8. De cada testemunha registra-se o que ela prova e o que respondeu

A lista traz nome completo, o fato que a testemunha presenciou e o modo de contato. Busca-se declaração escrita; a recusa também se registra, com o motivo dado. A testemunha sob risco é oferecida com pedido de sigilo da identidade, que o formulário prevê e que a Comissão pode garantir na audiência (Regulamento, art. 64.3); se o risco é grave e urgente, pede-se também medida cautelar em favor dela (art. 25).

## 9. Cada anexo é um arquivo, integral, com origem e impressão digital

Um arquivo por anexo, nomeado pelo número do rol e pelo conteúdo, dentro do limite de tamanho do Portal. O índice (`scripts/indice_anexos.py`) registra, de cada um, a origem (processo, evento ou folha, ou endereço e data da captura), o número de páginas, o tamanho, a data do documento principal e o SHA-256, e diz se o anexo está completo ou o que lhe falta. A origem, a data e o estado anotados valem só para o arquivo com aquele SHA-256: antes de trocar um anexo, guarda-se a versão anterior; depois, o anexo trocado volta a ser conferido por inteiro, origem, conteúdo e remissões, porque o índice não herda a conferência de outro arquivo. As páginas decisivas de cada anexo são abertas e olhadas depois da montagem, porque arquivo montado por programa pode sair com página trocada ou ilegível.

Antes de anexar, confere-se se o documento traz dado que identifica ou localiza testemunha ou outra pessoa sob risco. Só esse dado sai da cópia enviada; a retirada é marcada na página e registrada no índice, no campo do estado do anexo, e o original integral fica guardado na pasta do caso, para ser oferecido à Comissão com pedido de sigilo. Nada do conteúdo que prova o fato se oculta.
