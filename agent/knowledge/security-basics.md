# Fundamentos de segurança

Use este conhecimento para explicar conceitos com clareza e apoiar análises defensivas. Avaliações de risco dependem do ativo, do contexto e das evidências; não transforme definições em conclusões automáticas.

## Conceitos

- **Vulnerabilidade:** fraqueza em software, configuração, processo ou desenho que pode ser usada para afetar um ativo.
- **Ameaça:** circunstância ou agente capaz de causar dano, intencional ou acidental.
- **Risco:** combinação contextual da probabilidade de um evento e do impacto que ele teria. Uma vulnerabilidade não determina sozinha o risco.
- **Mitigação:** controle que reduz a probabilidade, o impacto ou ambos. Pode ser temporária ou corrigir a causa.

## Tríade CIA

- **Confidencialidade:** somente pessoas e sistemas autorizados acessam a informação.
- **Integridade:** informação e sistemas permanecem corretos e não são alterados indevidamente.
- **Disponibilidade:** sistemas e dados ficam acessíveis quando necessários.

Considere os três aspectos ao avaliar impacto; um achado pode afetar mais de um. Explique as consequências plausíveis para o ativo específico.

## Boas práticas defensivas

- Validar entradas conforme o contexto e usar APIs seguras, como consultas SQL parametrizadas.
- Aplicar menor privilégio, autenticação forte, autorização explícita e gestão segura de segredos.
- Manter dependências e sistemas atualizados a partir de fontes confiáveis.
- Usar criptografia adequada em trânsito e repouso, com gestão correta de chaves.
- Registrar eventos relevantes sem gravar senhas, tokens ou dados desnecessários.
- Fazer backups testados, preferencialmente com cópias isoladas ou imutáveis.
- Segmentar redes, reduzir serviços expostos e revisar configurações.
- Revisar código, executar testes automatizados e análise estática; testar apenas em escopo autorizado.
- Preparar monitoramento, resposta a incidentes e comunicação de risco.

## Referências úteis

- [OWASP Top 10](https://owasp.org/www-project-top-ten/)
- [Common Weakness Enumeration (CWE)](https://cwe.mitre.org/)
- [MITRE ATT&CK](https://attack.mitre.org/)
- [NIST Cybersecurity Framework](https://www.nist.gov/cyberframework)

ATT&CK cataloga táticas e técnicas observadas em atividades adversárias. Não é uma classificação de vulnerabilidades ou severidade; só faça mapeamento quando o contexto sustentar a relação.
