# Atividade-Final-Ciencia-De-Dados

| Nome                               | Frente |
| :--------------------------------- | :----- |
| Álvaro Lúcio Mousinho Coelho       | 1      |
| Letícia de Oliveira Soares Leandro | 2      |
| Marcos Vinycius Cavalcante         | 3      |
| Carlos Gabriel Monteiro de Sousa   | 4      |

## Briefing recebido: Briefing 3 - Gerência de Categorias de Produtos

Três perguntas de negócio:

- Quais categorias concentram mais problemas de atrasos e avaliações negativas?
- Quais categorias pagam frete desproporcional ao preço do produto?
- Quais categorias revisar primeiro, considerando volume e problemas ?

## [Link da base de dados](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce/data)

## [Link do deploy em streamlit](https://atividade-final-ciencia-de-dados-4-periodo-unifsa-grupo-1.streamlit.app/)

## Processo de Tratamento de Dados

- Verificação de valores impossíveis (como nulos, pesos e medidas negativos, entre outros.)
- Verificação de valores logicamente impossíveis (como datas de envio serem anteriores às datas de compra).
- Identificação do tipo e padrão de cada coluna em cada dataset, verificando também se todos os valores aderem corretamente.
- Verificação de valores mínimos e máximos de cada coluna, verificando se fazem sentido no contexto do negócio.

## Principais Desafios Encontrados

- Categorias ausentes.
- Avaliações incompletas.
- Associações não necessariamente sendo causalidades (Uma categoria se relacionar a diversos fatores, por exemplo).
- Atraso repetido de itens.

## Principais Conclusões

- Categorias com maior volume não necessariamente possuem as maiores taxas de avaliações negativas ou taxas de atraso.
- Categorias como `cama_mesa_banho` agregam uma quantidade expressiva de itens com avaliações negativas.
- Categorias como `audio` e outras menores possuem taxa de atraso elevada.
- As categorias `eletronicos` e `telefonia` se destacam no indicador `frete/preço`.
