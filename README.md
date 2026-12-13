# Gerenciador de Assinaturas de Entretenimento

Projeto desenvolvido para a Avaliação P3 com foco no tema **Entretenimento**, propondo um protótipo em Python para ajudar usuários a controlar gastos com múltiplas assinaturas digitais e montar um plano de rodízio dentro do orçamento mensal.

## Identificação

- **Instituição:** Universidade Federal do Maranhão - UFMA
- **Curso:** Bacharelado Interdisciplinar em Ciência e Tecnologia (BICT)
- **Disciplina:** CCCT0006 - FUNDAMENTOS DE COMPUTAÇÃO
- **Integrantes:**
  - John Crist de Carvalho Silva
  - Luís Filipe Rodrigues pessoa Medeiros
  - Mikael Henzo Figueiredo Souza de Oliveira
  - Eduardo Vitorio Santos Frazão Santana
  - Joadson Rodrigues de Souza

## Descrição do Problema

Com a popularização de plataformas de streaming de vídeo, música e jogos, tornou-se muito comum assinar vários serviços ao mesmo tempo. Como as cobranças são automáticas e divididas em valores relativamente baixos, o usuário muitas vezes não percebe quanto está gastando no total ao longo do mês e do ano — nem nota que continua pagando por plataformas que quase não usa ou que ficaram completamente paradas.

Esse cenário afeta principalmente estudantes, jovens adultos e famílias que querem aproveitar diferentes serviços de entretenimento, mas precisam respeitar um orçamento limitado. O problema não está apenas no preço individual de cada serviço, mas na falta de visibilidade sobre o real custo-benefício do que é assinado.

## Fundamentos Computacionais Utilizados

Para sair da ideia inicial até um protótipo funcional, aplicamos os pilares do **pensamento computacional** junto aos conceitos de **programação em Python**:

- **Decomposição:** dividimos o problema em partes independentes — cadastro e armazenamento dos dados, cálculo de custo por hora, classificação de uso, seleção das assinaturas dentro do orçamento e exibição do relatório.
- **Reconhecimento de padrões:** observamos que assinaturas caras com poucas horas de uso concentram a maior parte do desperdício, enquanto serviços com zero horas de uso podem ser pausados imediatamente sem impacto na rotina do usuário.
- **Abstração:** representamos cada serviço apenas pelos dados essenciais para a decisão (`nome`, `categoria`, `valor_mensal` e `horas_uso_mes`), descartando informações irrelevantes para o cálculo financeiro.
- **Algoritmo e programação:** implementamos um algoritmo que ordena as assinaturas pelo menor custo por hora e seleciona, dentro do teto de gastos informado, quais devem permanecer ativas no mês. No código (`gerenciador_assinaturas.py`), utilizamos listas e dicionários para estruturar os dados, funções para modularizar a lógica, estruturas condicionais e de repetição, ordenação com `sorted()`, tratamento de erros com `try/except` e persistência em arquivo `JSON`.

## Solução Proposta

A solução consiste em uma aplicação de terminal em Python (`gerenciador_assinaturas.py`) que recebe as assinaturas do usuário e o limite mensal que ele deseja gastar com entretenimento. A partir desses dados, o programa calcula automaticamente o gasto total mensal, a projeção anual e o custo real por hora assistida ou jogada em cada plataforma.

Com base no custo por hora, cada serviço é classificado em *Ótimo custo-benefício* (até R$ 2,00/h), *Uso regular* (até R$ 5,00/h), *Subutilizada* (acima de R$ 5,00/h) ou *Sem uso (Desperdício)*. Em seguida, o algoritmo monta uma recomendação prática: separa as assinaturas que entregam mais retorno dentro do orçamento definido e lista as demais para pausa ou rodízio nos meses seguintes, mostrando quanto o usuário economiza por mês e por ano.

Os dados ficam salvos localmente em `assinaturas.json` e o protótipo também conta com um conjunto de assinaturas de exemplo para testes rápidos:

```bash
python3 gerenciador_assinaturas.py
```

Para executar a demonstração direta com dados de exemplo:

```bash
python3 gerenciador_assinaturas.py --demo
```

## Reflexão Crítica

Espaço destinado ao relato individual de cada integrante sobre o aprendizado na disciplina:

- **[John Crist de Carvalho Silva]:** Passar por essa disciplina mudou bastante o jeito como eu olho para a computação no dia a dia. Antes de sair escrevendo código, fez muito sentido entender a base de tudo, desde a diferença entre os tipos de software e hardware até os cinco pilares da programação, que me deram o norte para começar no Python com variáveis, condicionais e laços de repetição. Mas foi quando entramos em listas que a matéria para mim ficou boa, antes eu vivia criando muitas variáveis, e parar de criar uma variável para cada coisa, montar coleções, quebrar a cabeça com erros chatos, testar o que podia dar errado e ver um catálogo de CRUD ganhando forma deu outra cara para o aprendizado.
- **[Luís Filipe Rodrigues pessoa Medeiros]:** [A disciplina de Fundamentos de Computação foi importante para criar e consolidar minha base teórica e prática na área. Começamos estruturando o raciocínio com pensamento computacional, lógica de programação, pseudocódigo e fluxogramas. Um dos pontos que mais agregou foi entender o que acontece por baixo dos panos: estudar a arquitetura de Von Neumann, CPU, memórias e barramentos, além de bases numéricas e tabela ASCII, conectou muito bem hardware e software. Na prática com Python, aprofundei variáveis, condicionais (if/elif/else e match case) e listas, com foco em boas práticas, refatoração e versionamento de código. No geral, a disciplina me deu uma base sólida para os próximos passos na computação. ]
- **[Mikael Henzo Figueiredo Souza de Oliveira]:** [Durante as aulas de Fundamentos da Computação, aprendi conceitos importantes sobre o mundo da tecnologia e da informática. Estudei lógica de programação, desenvolvimento de algoritmos e tive meus primeiros contatos com a linguagem Python, aprendendo a trabalhar com comandos, variáveis e estruturas condicionais.

Também conheci melhor os componentes de um computador, entendendo a função do hardware e do software, além do funcionamento da memória e do processador. As aulas também abordaram sistemas de numeração, conversão de bases e estruturas de dados.

No geral, essas aulas contribuíram para ampliar meus conhecimentos na área da computação e desenvolver meu raciocínio lógico, mostrando como esses conceitos são utilizados na programação e no funcionamento dos computadores.]
- **[Eduardo Vitorio Santos Frazão Santana]:** [Durante as aulas de Fundamentos de Computação, aprendi sobre lógica de programação, pensamento computacional e como criar algoritmos. Também tive contato com Python, aprendendo a usar variáveis, condicionais, listas e operações.

Além disso, estudei sobre o funcionamento dos computadores, como hardware, software, memória e processador. Também aprendi sobre conversão de bases numéricas e estruturas de dados.

Essas aulas foram importantes para aumentar meus conhecimentos sobre computação e entender melhor como a programação funciona na prática.]
- **[Joadson Rodrigues de Souza]:**
Essa disciplina foi o meu primeiro contato com a programação, e gostei bastante da experiência. Começamos pelo pensamento computacional e pela lógica de programação, o que me ajudou a entender como dividir um problema em partes e organizar a solução em pseudocódigo e fluxograma antes de escrever o código. Também conheci a base da computação, como hardware, software, arquitetura de computadores e conversão de bases. O que mais gostei foi aprender a programar em Python: trabalhar com variáveis, condicionais, listas e dicionários e ver um CRUD funcionando nos laboratórios. Hoje vejo a programação como uma ferramenta para resolver problemas do dia a dia e quero continuar aprendendo.
