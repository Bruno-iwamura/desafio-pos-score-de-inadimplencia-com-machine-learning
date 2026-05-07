O que esses nulos significam na prática?

EXT_SOURCE_1 tem apenas 134 mil de 307 mil — ou seja, 56% de nulos. Isso significa que para mais da metade dos clientes, o bureau externo não retornou score. Pode ser cliente sem histórico de crédito, CPF novo, ou simplesmente o bureau não tinha dados. Já EXT_SOURCE_2 tem quase todos preenchidos — fonte diferente, cobertura muito maior.
OCCUPATION_TYPE com muitos nulos faz sentido: nem todo formulário de solicitação captura ocupação, e clientes autônomos muitas vezes deixam em branco.
As colunas de imóvel com nulos altos também fazem sentido — só clientes que declararam imóvel próprio teriam esses dados preenchidos.
Isso tudo vai para a seção de qualidade de dados do documento.

Qualidade dos Dados

Grupo 1 — acima de 47% de nulos
São quase todas as colunas de imóvel: APARTMENTS_AVG, LIVINGAREA_AVG, FLOORSMAX_MODE, etc. A razão é simples: só clientes que declararam imóvel próprio têm esses dados. Quem mora de aluguel ou não declarou patrimônio — nulo. Não é dado faltando por falha, é dado estruturalmente ausente. Isso muda a estratégia de tratamento.
Grupo 2 — entre 13% e 56%
EXT_SOURCE_1 (56%), EXT_SOURCE_3 (19%), AMT_REQ_CREDIT_BUREAU_* (13%), OCCUPATION_TYPE (31%). São dados externos — bureau de crédito e ocupação. Ausência aqui significa que o bureau não tinha informação sobre aquele cliente, ou ele não preencheu. Também estrutural, mas com impacto maior porque essas colunas tendem a ser muito preditivas.
Grupo 3 — abaixo de 1%
NAME_TYPE_SUITE, DEF_30/60, EXT_SOURCE_2, AMT_GOODS_PRICE, AMT_ANNUITY. Nulos residuais — provavelmente falhas pontuais de sistema ou campos deixados em branco por engano. Tratamento simples.

A decisão de tratamento para cada grupo é diferente:

Grupo 1: não faz sentido imputar — o nulo é informação. Vira uma feature binária TEM_DADOS_IMOVEL.
Grupo 2: depende da coluna — EXT_SOURCE com 56% de nulo exige decisão cuidadosa.
Grupo 3: imputação simples por mediana ou moda.

Cash loans tem taxa de default de 8,35% contra 5,48% em Revolving loans — uma diferença relevante.
O que isso significa para o modelo: o tipo de contrato carrega sinal preditivo. Clientes de Cash loans dão default com mais frequência, então essa coluna provavelmente vai aparecer como feature importante. No mundo real isso também faz sentido intuitivo — empréstimo pessoal tem parcelas fixas que comprometem renda, cartão rotativo tem mais flexibilidade de pagamento mínimo.

Maternity leave tem 5 clientes e Unemployed tem 22. As taxas altíssimas de 40% e 36% são ruído estatístico puro — com 5 casos, basta 2 defaults para a taxa ir a 40%. Isso não é um padrão, é coincidência amostral.
Isso tem uma implicação prática importante para o modelo: categorias com volume muito baixo podem causar instabilidade no treinamento. A solução na fase de preparação será agrupar essas categorias raras numa categoria "Outros" para não introduzir ruído.

----------------------------------------------------------------------------------------------------------


O que entrou: 307.511 registros, 122 colunas brutas, 67 com nulos, dados de datas codificados negativamente, código sentinela disfarçado de valor numérico.
O que saiu: 307.511 registros, 172 features prontas para o modelo, zero nulos, todas as variáveis numéricas ou binárias.
Decisões tomadas:

Código sentinela 365243 virou flag + NaN em vez de ser simplesmente removido
Colunas de imóvel com 50%+ de nulos viraram uma única flag binária
EXT_SOURCE_1 imputado pela mediana por ser preditivo demais para descartar
Contagens de bureau imputadas com zero por semântica — ausência significa zero consultas
Categorias raras agrupadas em "Outros" para evitar ruído
Split estratificado para preservar proporção de 8% de default em treino e teste