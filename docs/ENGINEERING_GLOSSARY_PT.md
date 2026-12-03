# Guia de Engenharia — explicação em português europeu

Este guia explica os conceitos usados no portefólio. O objetivo é conseguires falar sobre as decisões técnicas numa entrevista, sem decorar palavras sem compreender o seu significado.

## 1. Linguagens e formatos

- **Python** — linguagem de programação de alto nível, com sintaxe legível e ecossistema forte em APIs, automação, ciência de dados, simulação e IA. É usada no AEROSYS, SENTINEL, CLOUD e INTELLIGENCE.
- **Kotlin** — linguagem moderna, estaticamente tipada, interoperável com Java e muito usada no Android. É a linguagem da aplicação MOBILE.
- **TypeScript** — JavaScript com um sistema de tipos estático. Ajuda a detetar incompatibilidades antes da execução e é usado no frontend do SENTINEL.
- **SQL** — linguagem para consultar e manipular dados em bases de dados relacionais.
- **YAML** — formato legível para configuração, usado, por exemplo, para descrever missões e pipelines.
- **JSON** — formato de troca de dados estruturados, comum em APIs e ficheiros de configuração.
- **Markdown** — formato de texto simples para documentação, como os ficheiros README.

## 2. Backend, APIs e arquitetura

- **Backend** — parte do sistema que trata regras de negócio, autenticação, processamento e acesso a dados; normalmente corre num servidor.
- **Frontend** — interface com que a pessoa interage, normalmente no browser ou numa aplicação.
- **API** — contrato que permite a dois programas comunicarem. Define operações, dados de entrada e respostas.
- **REST** — estilo de desenho de APIs HTTP que organiza recursos e usa métodos como GET, POST, PATCH e DELETE.
- **HTTP** — protocolo de comunicação usado na Web. `200` indica sucesso, `201` criação, `204` sucesso sem corpo, `404` recurso não encontrado e `422` dados inválidos.
- **FastAPI** — framework Python para construir APIs, com validação de dados e documentação OpenAPI automática.
- **Pydantic** — biblioteca que valida dados com base em modelos e tipos Python.
- **OpenAPI / Swagger UI** — especificação e interface interativa que descrevem e permitem experimentar uma API.
- **Microserviço** — serviço pequeno e autónomo, com responsabilidade bem delimitada, que comunica com outros serviços através de contratos.
- **Sistema distribuído** — sistema cujos componentes executam em processos ou máquinas diferentes e comunicam através de rede. Introduz desafios de latência, falhas parciais, consistência e observabilidade.

## 3. Bases de dados e persistência

- **Base de dados** — sistema organizado para guardar e consultar informação.
- **Relacional** — modelo que organiza dados em tabelas relacionadas; PostgreSQL e SQLite são exemplos.
- **SQLite** — base de dados relacional embutida, simples de distribuir e útil para protótipos e aplicações locais.
- **PostgreSQL** — sistema relacional robusto, adequado a aplicações multiutilizador e produção.
- **Persistência** — capacidade de manter dados depois de a aplicação terminar. Uma variável em memória perde-se quando o processo reinicia.
- **Migração** — alteração versionada do esquema da base de dados sem perder controlo sobre a evolução dos dados.

## 4. Qualidade e entrega de software

- **Teste unitário** — verifica uma unidade pequena, como uma função, isoladamente.
- **Teste de integração** — verifica a interação entre componentes, por exemplo uma rota HTTP e a camada de dados.
- **Regressão** — defeito introduzido ao alterar algo que funcionava; testes ajudam a detetá-lo.
- **CI (Continuous Integration)** — execução automática de verificações, como testes e análise estática, quando o código muda.
- **CD (Continuous Delivery/Deployment)** — automatização da preparação ou publicação de versões.
- **Lint** — análise estática que deteta problemas de estilo e padrões potencialmente perigosos.
- **Refactoring** — melhorar a estrutura interna sem alterar o comportamento observável.
- **Versionamento semântico** — `MAJOR.MINOR.PATCH`: alterações incompatíveis, novas funcionalidades compatíveis e correções.

## 5. Infraestrutura e operações

- **Docker** — tecnologia para empacotar uma aplicação e dependências numa imagem executável em contentores.
- **Contentor** — processo isolado que executa a aplicação usando uma imagem.
- **Dockerfile** — instruções para construir uma imagem Docker.
- **CI/CD pipeline** — sequência automatizada que compila, testa, valida e eventualmente publica software.
- **Logging** — registo de eventos relevantes durante a execução.
- **Observabilidade** — capacidade de perceber o estado interno de um sistema através de logs, métricas e traces.
- **Variável de ambiente** — configuração fornecida ao processo sem a colocar diretamente no código; útil para segredos e diferenças entre ambientes.

## 6. Inteligência artificial e dados

- **Dataset** — conjunto de dados usado para análise ou treino.
- **Feature** — variável de entrada usada por um modelo.
- **Label / target** — resultado que o modelo tenta prever.
- **Machine Learning** — área da IA em que algoritmos aprendem padrões a partir de dados.
- **Classificação** — previsão de uma categoria, por exemplo classe A ou B.
- **Regressão logística** — algoritmo de classificação que estima probabilidades através de uma função logística; apesar do nome, é usado frequentemente para classificação.
- **Treino** — fase em que o modelo ajusta parâmetros usando dados de treino.
- **Teste / hold-out** — dados reservados para avaliar o modelo em exemplos não usados no treino.
- **StandardScaler** — transforma features para escala comparável, tipicamente média zero e desvio padrão um, usando estatísticas aprendidas apenas no treino.
- **Data leakage** — fuga de informação do conjunto de teste para o treino ou pré-processamento, que torna as métricas artificialmente otimistas.
- **Accuracy** — proporção de previsões corretas.
- **ROC-AUC** — mede a capacidade de ordenar exemplos positivos acima dos negativos ao longo de vários limiares. Não substitui a análise de custos, calibração ou desempenho por subgrupos.
- **Reprodutibilidade** — capacidade de repetir uma experiência com os mesmos dados, configuração e sementes e obter resultados consistentes.

## 7. Robótica, aeronáutica e controlo (AEROSYS)

- **6-DOF (six degrees of freedom)** — modelo com três movimentos de translação (eixos x, y, z) e três rotações (roll, pitch, yaw).
- **Dinâmica** — descreve como forças e momentos alteram o movimento ao longo do tempo.
- **Cinemática** — descreve posição e orientação sem explicar as forças que causam o movimento.
- **Quaternion** — representação matemática da orientação 3D que evita algumas singularidades dos ângulos de Euler.
- **RK4 (Runge–Kutta de quarta ordem)** — método numérico para aproximar a solução de equações diferenciais.
- **PID** — controlador proporcional-integral-derivativo; combina erro atual, erro acumulado e tendência do erro para calcular uma ação de controlo.
- **Waypoint** — ponto de referência que um veículo simulado deve alcançar.
- **Telemetria** — medições registadas ao longo da simulação, como posição, velocidade e orientação.
- **Monte Carlo** — técnica que repete uma experiência muitas vezes com variações aleatórias para estudar sensibilidade e incerteza.
- **NED / FRD** — convenções de eixos: North-East-Down e Forward-Right-Down. É essencial documentar a convenção para não trocar sinais ou eixos.

## 8. Cibersegurança (SENTINEL)

- **Asset** — ativo que uma organização quer proteger, como servidor, domínio ou aplicação.
- **Exposure** — condição que aumenta a possibilidade de um ativo ser alcançado ou atacado.
- **Vulnerability** — fraqueza que pode ser explorada; a sua existência não significa automaticamente que houve comprometimento.
- **Risk** — combinação de probabilidade e impacto, dependente do contexto.
- **Risk prioritisation** — ordenar problemas para tratar primeiro os que apresentam maior risco.
- **Threat modelling** — processo estruturado para identificar ativos, ameaças, superfícies de ataque e controlos.
- **MITRE ATT&CK** — base de conhecimento que organiza táticas e técnicas observadas em comportamentos adversários.
- **Defensive security** — práticas para reduzir exposição, detetar incidentes e melhorar a resiliência. O SENTINEL é apresentado como ferramenta defensiva.

## 9. Android (MOBILE)

- **Jetpack Compose** — toolkit declarativo para construir interfaces Android com Kotlin.
- **Composable** — função que descreve uma parte da interface.
- **Recomposition** — atualização das partes da interface quando o estado observado muda.
- **State** — valor que influencia o que é apresentado no ecrã.
- **LazyColumn** — lista vertical que cria os elementos à medida que são necessários.
- **Material 3** — sistema de componentes e estilos de interface.
- **Gradle** — ferramenta de automação de builds e gestão de dependências usada no Android.
- **SDK** — conjunto de ferramentas e bibliotecas para desenvolver para uma plataforma.

## 10. Como explicar o portefólio numa entrevista

> "Construí um portefólio com cinco projetos complementares. O AEROSYS explora simulação dinâmica e controlo; o SENTINEL aborda priorização defensiva de exposição; o CLOUD demonstra desenho de APIs e validação; o MOBILE apresenta uma interface Android nativa em Kotlin e Compose; e o INTELLIGENCE demonstra um pipeline de Machine Learning reproduzível. Em todos procurei separar responsabilidades, documentar decisões, testar o comportamento e declarar limitações em vez de apresentar protótipos como produtos de produção."

Não afirmes que uma tecnologia está dominada só por estar num projeto. Explica o que implementaste, que problema resolve, como testaste e o que falta melhorar.
