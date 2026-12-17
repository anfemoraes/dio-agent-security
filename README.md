# DIO Agent — Segurança e análise de vulnerabilidades

Uma evolução educacional do [DIO Agent](https://github.com/digitalinnovationone/dio-agent), que preserva o mentor de estudos original e acrescenta uma especialização defensiva em AppSec. A skill guia a conversa para entender o contexto, avaliar impacto, probabilidade e severidade, e planejar uma correção verificável — não para fornecer uma receita de exploração.

## Especialização

Escolhi análise defensiva de vulnerabilidades porque segurança exige mais que apontar um padrão suspeito: é preciso confirmar o contexto autorizado, entender o ativo e os dados em risco, comunicar incertezas e orientar uma correção proporcional. O agente pergunta uma coisa por vez e não recomenda comandos que possam afetar sistemas antes de confirmar escopo e autorização.

### Arquivos criados e alterados

- `skills/vulnerability-analysis/SKILL.md`: processo da análise, perguntas iniciais, matriz qualitativa de risco, formato do relatório e validação pós-correção.
- `skills/vulnerability-analysis/README.md`: explicação da skill, limites e exemplos de uso.
- `agent/knowledge/security-basics.md`: vulnerabilidade, ameaça, risco, CIA e práticas defensivas.
- `agent/persona.md`: tom de mentor AppSec que explica incertezas e prioriza mitigação.
- `AGENTS.md`: registro da skill, referência ao conhecimento e limites de segurança.
- `skills/README.md`: índice da nova skill.
- `examples/app.py` e `examples/app_fixed.py`: demonstração local de SQL montado por concatenação e sua correção com parâmetros.
- `examples/test_login.py`: testes locais de comportamento esperado, sem payloads de exploração.

## Como executar no Hermes

1. Instale o Hermes seguindo a [documentação oficial](https://hermes-agent.nousresearch.com/docs/).
2. Clone este repositório e entre na pasta que contém `AGENTS.md`:

   ```bash
   git clone https://github.com/anfemoraes/dio-agent-security.git
   cd dio-agent-security
   ```

3. Inicie o Hermes a partir dessa pasta, seguindo o comando de execução documentado para sua instalação. Assim o harness poderá ler as instruções locais.
4. Para experimentar a skill, peça: “Analise o login em `examples/app.py` como AppSec. Antes de sugerir ações, confirme o contexto; depois explique risco e uma correção segura.”

O nome e as opções de comando do Hermes podem mudar; consulte a documentação oficial instalada. Não é necessário treinar ou ajustar um modelo: as orientações estão nos arquivos Markdown.

## Exemplo seguro: SQL Injection

`examples/app.py` é uma amostra intencionalmente vulnerável, isolada em SQLite e sem servidor de rede. `examples/app_fixed.py` mostra a mesma intenção usando consulta parametrizada. Os testes cobrem credenciais fictícias e a funcionalidade normal; não incluem instruções nem payloads para contornar autenticação.

Execute os testes com Python 3:

```bash
python -m unittest discover -s examples -v
```

Uma análise correta pode associar a falha a **CWE-89** e discutir **MITRE ATT&CK T1190 (Exploit Public-Facing Application)** somente se o cenário realmente envolver aplicação pública e exploração. ATT&CK descreve comportamento adversário, não é uma classificação de severidade nem prova de explorabilidade. A skill proíbe inventar mapeamentos ou alegar que uma correção foi validada sem evidência.

## Formato esperado da análise

O agente deve apresentar ativo e escopo, evidências observadas, impacto em confidencialidade/integridade/disponibilidade, probabilidade contextual, severidade qualitativa, confiança, recomendações priorizadas, referências e passos seguros para reteste. Se faltarem dados que alterem a avaliação, pergunta antes de concluir.

## Melhoria escolhida

Além da skill solicitada, incluí uma matriz explícita para tornar as avaliações comparáveis. Ela é uma triagem qualitativa (não CVSS): combina impacto e probabilidade no contexto declarado, registra a confiança separadamente e explica o que mudaria a classificação. O exemplo corrigido permite comparar a construção insegura com parâmetros vinculados sem executar um ataque.

## Origem e execução

Este repositório mantém a estrutura e as instruções do projeto base da DIO, com a especialização documentada nos arquivos acima. Para conhecer outras skills e o uso geral do agente, consulte [skills/README.md](skills/README.md) e [a documentação original](https://github.com/digitalinnovationone/dio-agent).

## Limites do laboratório

Use os exemplos apenas para estudo local. Não teste em sistemas de terceiros. Não inclua credenciais reais, não exponha o processo de demonstração como serviço e não interprete os exemplos como autorização para avaliar aplicações reais. A skill direciona pedidos ofensivos para análise de código, laboratórios próprios, correções e validações não destrutivas.
