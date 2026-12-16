# Skills do GuardAI

## O que é uma skill

Uma **skill** é um guia passo a passo que ajuda o GuardAI a executar uma tarefa específica de forma consistente. Em vez de improvisar, o agente segue um processo claro.

Cada skill fica em uma pasta com um arquivo `SKILL.md`. O registro oficial e as condições de uso ficam na seção **Skills** do [`AGENTS.md`](../AGENTS.md).

## Como o agente usa as skills

A pessoa não precisa chamar uma skill pelo nome. O GuardAI identifica a necessidade pela conversa e aplica o processo correspondente.

Por exemplo, ao compartilhar código com uma possível falha de segurança, o GuardAI usa a skill de análise de vulnerabilidade para entender o contexto, avaliar o risco e orientar uma correção defensiva.

## Skills disponíveis

| Skill | Para que serve | Guia |
|-------|----------------|------|
| Plano de estudos | Organizar o aprendizado e definir uma sequência de estudos | [`study-plan`](study-plan/SKILL.md) |
| Destravar desafio | Receber dicas para avançar em desafios de código ou projeto | [`unblock-challenge`](unblock-challenge/SKILL.md) |
| Explicar conceito | Entender um conceito, termo ou tecnologia | [`explain-concept`](explain-concept/SKILL.md) |
| Pesquisa na web | Encontrar informação atual ou verificável | [`web-search`](web-search/SKILL.md) |
| Revisão de portfólio | Obter feedback sobre portfólio ou GitHub | [`portfolio-review`](portfolio-review/SKILL.md) |
| Caminho AI Builder | Conhecer a Carreira AI Builder da DIO | [`ai-builder-path`](ai-builder-path/SKILL.md) |
| Análise de vulnerabilidade | Avaliar falhas, impacto, probabilidade, severidade e correções com foco defensivo | [`vulnerability-analysis`](vulnerability-analysis/README.md) |

## Como criar uma nova skill

1. Crie uma pasta em `skills/` com um nome curto em inglês, como `vulnerability-analysis`.
2. Adicione um `SKILL.md` com cabeçalho YAML (`name`, igual ao nome da pasta, e `description`) e um processo passo a passo. Use as skills existentes como modelo.
3. Registre a skill na tabela **Skills** do `AGENTS.md` e neste README para que o agente e as pessoas saibam quando usá-la.

Mantenha a skill curta e direta. Ela é lida pelo agente quando necessária.
