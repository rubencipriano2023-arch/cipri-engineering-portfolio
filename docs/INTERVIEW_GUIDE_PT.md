# Como apresentar o portefólio numa entrevista

Este guia ajuda a explicar o trabalho com rigor. Não memorizes frases: compreende o problema, as escolhas e as limitações.

## Estrutura de resposta em 90 segundos

1. **Problema:** que necessidade técnica o projeto explora?
2. **Solução:** que componentes construíste e como comunicam?
3. **Decisões:** por que escolheste esta linguagem, framework ou arquitetura?
4. **Validação:** que testes executaste e o que medem?
5. **Limitações:** o que ainda falta para uma utilização real?
6. **Próximo passo:** qual seria a primeira melhoria e porquê?

## CIPRI AEROSYS

- **Problema:** estudar a interação entre dinâmica simplificada, ambiente, sensores, orientação e controlo.
- **Solução:** simulador numérico Python com integração temporal, estado de atitude por quaternion, controlador e recolha de telemetria.
- **Porquê Python:** permite experimentar rapidamente modelos numéricos e tem um ecossistema científico forte. Num sistema embarcado de tempo real, C++ poderia ser uma extensão adequada.
- **Validação:** testes unitários de matemática, dinâmica, ambiente, controlo e simulação; experiências exploratórias.
- **Limitação:** parâmetros simplificados e não calibrados com dados de voo. Não é certificado nem adequado para controlo de aeronaves reais.

## CIPRI SENTINEL

- **Problema:** transformar inventários de ativos e vulnerabilidades em informação de risco priorizada.
- **Solução:** backend HTTP com validação de dados, persistência de desenvolvimento e interface web.
- **Porquê FastAPI:** tipagem Python, validação com Pydantic e documentação OpenAPI automática.
- **Segurança:** âmbito defensivo; não alegar que o MVP executa um scanner ou substitui uma equipa SOC.
- **Próximo passo:** autenticação robusta, RBAC, trilho de auditoria, importação resiliente e testes de segurança.

## CIPRI CLOUD

- **Problema:** demonstrar desenho de API, validação de pedidos, códigos HTTP e separação entre modelos de entrada e saída.
- **Solução:** serviço REST de tarefas com operações CRUD básicas.
- **Porquê FastAPI/Pydantic:** contratos tipados e validação automática.
- **Limitação:** dados em memória desaparecem ao reiniciar; não existe autenticação nem persistência durável.
- **Próximo passo:** PostgreSQL, migrações, autenticação, autorização, observabilidade e testes de integração.

## CIPRI MOBILE

- **Problema:** apresentar projetos num formato nativo Android.
- **Solução:** interface declarativa em Jetpack Compose, estado local e componentes Material 3.
- **Porquê Kotlin:** linguagem moderna, tipada e suportada oficialmente no ecossistema Android.
- **Limitação:** demonstração local, sem backend, sincronização ou versão iOS.
- **Próximo passo:** arquitetura MVVM, camada de domínio, persistência local, testes Compose e acessibilidade.

## CIPRI INTELLIGENCE

- **Problema:** demonstrar um pipeline de classificação tabular reproduzível.
- **Solução:** preparação de dados, divisão treino/teste, treino, métricas e serialização do modelo.
- **Porquê scikit-learn:** ferramentas consistentes para pipelines clássicos, avaliação e prototipagem.
- **Validação:** semente fixa e métricas calculadas em dados de teste.
- **Limitação:** um dataset público e pequeno não prova generalização nem aptidão operacional.
- **Próximo passo:** validação cruzada, calibração, análise de enviesamento, monitorização de drift e documentação de proveniência.

## Perguntas técnicas que deves conseguir responder

- Qual é a diferença entre uma linguagem, uma biblioteca e uma framework?
- O que é uma API REST? O que significam GET, POST, PATCH e DELETE?
- Qual é a diferença entre autenticação e autorização?
- O que é uma base de dados relacional? Por que não usar armazenamento em memória em produção?
- O que é CI/CD? O que valida o pipeline e o que não valida?
- O que é um teste unitário versus um teste de integração?
- O que significa uma métrica de classificação e por que a accuracy pode enganar?
- O que é um controlador PID e quais são os efeitos de P, I e D?
- Por que razão uma simulação não substitui validação física?

## Regra de honestidade

Distingue sempre entre **implementado**, **testado**, **executado localmente**, **validado em ambiente real** e **planeado**. São estados diferentes. Nunca digas que uma funcionalidade foi publicada, certificada ou validada se isso não aconteceu.
