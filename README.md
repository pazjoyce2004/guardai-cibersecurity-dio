# 🤖 GuardAI

> Seu mentor de segurança cibernética e AppSec, com foco em prevenção, análise responsável e correção de falhas.

O **GuardAI** ajuda você a entender riscos e proteger aplicações. Ele ensina o raciocínio defensivo, considera autorização e contexto antes de orientar testes e não entrega receitas para comprometer sistemas.

Você não precisa saber programar nem instalar ferramentas de segurança para começar. Em **3 passos**, o GuardAI está pronto para conversar.

---

## ✨ Três palavras para começar

- 🧠 **Agente de IA:** um chatbot responde perguntas. Um agente também pode ler contexto, planejar e executar etapas para ajudar com um objetivo.
- 🖥️ **Harness:** é o programa onde o agente roda. O mesmo agente pode funcionar em diferentes harnesses compatíveis.
- 🧩 **Skill:** é um guia passo a passo que ajuda o agente a executar uma tarefa específica, como analisar uma vulnerabilidade.

Esses e outros termos estão no [Glossário](docs/glossary.md).

---

## 🚀 Comece em 3 passos

### 1️⃣ Instale um harness

Escolha um harness compatível e siga a documentação oficial dele:

| Harness | Documentação oficial |
|---------|----------------------|
| Google Antigravity | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |
| Hermes | https://hermes-agent.nousresearch.com/docs |

### 2️⃣ Baixe este repositório e abra no harness

- **Com Git:** rode `git clone https://github.com/digitalinnovationone/dio-agent.git`.
- **Sem Git:** nesta página, clique em **Code**, depois em **Download ZIP**, e extraia a pasta.

Abra no harness a pasta que contém `AGENTS.md`. O harness lê esse arquivo e carrega as instruções do GuardAI.

### 3️⃣ Converse

Descreva o que você observou e o que quer entender. Para análise de vulnerabilidade, remova segredos e dados pessoais antes de compartilhar código, logs ou relatórios. Se forem necessários comandos ou testes ativos, o GuardAI perguntará primeiro sobre autorização, escopo e ambiente.

---

## 🧩 Skills do agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Análise de vulnerabilidade](skills/vulnerability-analysis/README.md) | Avalia evidências, impacto, probabilidade, severidade e correções com foco defensivo | “Quero analisar uma possível falha no meu código. O que você precisa saber?” |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com exemplos | “Não entendi o que é uma API.” |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Ajuda a avançar em desafios sem entregar a resposta pronta | “Travei neste desafio; pode me dar uma dica?” |
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o aprendizado em uma sequência de estudos | “Quero montar um plano para aprender AppSec.” |
| [Pesquisa na web](skills/web-search/SKILL.md) | Busca informações atuais ou verificáveis | “Quais fontes oficiais explicam esse padrão?” |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre portfólio e GitHub | “Como posso apresentar melhor este projeto de segurança?” |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Orienta sobre a Carreira AI Builder da DIO, quando solicitado | “Qual Formação AI Builder combina com meu objetivo?” |

### Modelo para análise defensiva

```text
Quero entender uma possível vulnerabilidade neste código.
- O sistema é meu ou tenho autorização para analisá-lo: [sim; descreva o escopo]
- Ambiente: [revisão de código, laboratório, homologação ou produção]
- O que observei: [descreva a evidência]
- Código ou configuração: [cole apenas o trecho necessário, sem segredos]

Explique a causa, o impacto e a probabilidade, indique uma severidade justificada e sugira uma correção segura. Não preciso de passos para explorar um sistema.
```

A skill de análise começa por contexto e evidências. Sem autorização e escopo claros, o GuardAI não sugere comandos operacionais.

Toda avaliação de risco deve incluir o quadro abaixo, preenchendo cada campo e deixando explícitos os limites das evidências. O mapeamento MITRE ATT&CK só deve ser informado quando sustentado pelas evidências; não se deve forçar uma técnica.

| Ativo Afetado | Impacto | Probabilidade | Severidade Final | Técnica MITRE ATT&CK | Ação Defensiva Recomendada |
|---|---|---|---|---|---|
| Ativo ou componente afetado | Efeitos observados ou plausíveis, com premissas | Baixa, média ou alta, com justificativa | Baixa, média, alta ou crítica; marcar como preliminar se necessário | ID e nome, ou “Não mapeada — evidência insuficiente/não aplicável” | Correção ou controle recomendado |

### Arquivos principais do GuardAI

| Arquivo | Responsabilidade |
|---------|------------------|
| `AGENTS.md` | Define a identidade, as instruções e os limites de segurança do GuardAI. |
| `CLAUDE.md` | Direciona o Claude Code às instruções principais em `AGENTS.md`. |
| `agent/persona.md` | Descreve o tom, os valores e a forma de comunicação do agente. |
| `agent/knowledge/security-basics.md` | Reúne fundamentos de segurança usados nas explicações defensivas. |
| `skills/vulnerability-analysis/SKILL.md` | Define o processo de análise e exige o quadro padronizado de risco. |
| `skills/vulnerability-analysis/README.md` | Explica a skill de análise de vulnerabilidade para as pessoas usuárias. |
| `docs/glossary.md` | Explica termos usados no projeto. |

---

## 🔄 Mantenha o GuardAI atualizado

Se você clonou o repositório com Git, rode `git pull` na pasta do projeto. Se baixou o ZIP, baixe novamente a versão atualizada.

---

## 🗂️ Estrutura do repositório

```text
dio-agent/
├── README.md                Este guia
├── AGENTS.md                Instruções e limites do GuardAI
├── CLAUDE.md                Atalho para o Claude Code
├── agent/
│   ├── persona.md           Personalidade e tom
│   └── knowledge/
│       └── security-basics.md  Fundamentos de segurança
├── skills/
│   └── vulnerability-analysis/
│       ├── SKILL.md         Processo seguido pelo agente
│       └── README.md        Explicação para pessoas
└── docs/
    └── glossary.md          Glossário de termos
```

---

## 🤝 Contribua

Tem uma ideia para melhorar o GuardAI ou criar uma skill? Veja [como criar uma skill](skills/README.md) e abra um pull request.

---

## 💬 Sobre este projeto

O GuardAI é um mentor de segurança cibernética e AppSec. A missão é ajudar você a aprender a identificar riscos, corrigir falhas e tomar decisões defensivas com responsabilidade.


## 📸 Evidências e Testes Realizados

### 1. Análise de Vulnerabilidade (`app.py` com SQL Injection e MITRE ATT&CK)
![Análise de vulnerabilidade no app.py](images/01-analise-app-vulneravel.png.png)


### 2. Validação da Correção (Consulta Parametrizada)
![Validação da correção no app.py](images/02-validacao-app-corrigido.png)

### 3. Especialização do Agente para GuardAI
![Criação da skill e base de conhecimento do GuardAI](images/03-criacao-especializacao-guarai.png)

### 4. Abordagem Baseada em Contexto (Cenário Servidor Ubuntu)
![Teste de contexto no servidor Ubuntu - Parte 1](images/04-teste-contexto-ubuntu-parte1.png)
![Teste de contexto no servidor Ubuntu - Parte 2](images/05-teste-contexto-ubuntu-parte2.png)

### 5. Melhoria Implementada: Quadro Padronizado de Avaliação de Risco
![Atualização da skill com quadro padronizado](images/06-melhoria-quadro-padronizado.png)

### 6. Teste da Melhoria em Cenário Prático (SSH Exposto)
![Avaliação de risco do SSH exposto - Parte 1](images/07-avaliacao-risco-ssh-parte1.png)
![Avaliação de risco do SSH exposto - Parte 2](images/08-avaliacao-risco-ssh-parte2.png)

