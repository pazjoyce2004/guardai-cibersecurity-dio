# Glossário

Termos usados neste projeto, explicados de forma simples. Se algum conceito de segurança não estiver aqui, consulte também [`agent/knowledge/security-basics.md`](../agent/knowledge/security-basics.md).

## Agente de IA

Um agente de IA é um programa baseado em inteligência artificial que não apenas responde perguntas, mas também usa contexto e executa etapas para alcançar um objetivo.

*Analogia:* um assistente que, em vez de só indicar uma receita, ajuda a organizar o preparo com você.

O GuardAI é um agente de IA voltado à aprendizagem de segurança cibernética e AppSec, com foco defensivo.

## Harness

Um harness é o programa que dá “vida” a um agente. É o ambiente onde ele roda, conversa com você e pode ler os arquivos do projeto. Exemplos: Google Antigravity, Claude Code e Hermes.

*Analogia:* o agente é o mentor e o harness é a sala onde vocês se encontram. O mesmo agente pode atender em salas diferentes.

## Skill

Uma skill é um guia passo a passo para uma tarefa específica do agente.

*Analogia:* são as receitas de um cozinheiro; cada receita orienta o preparo de um prato.

As skills disponíveis estão listadas no [README](../README.md), e suas regras de uso estão em `AGENTS.md`.

## Repositório

Um repositório (ou “repo”) é uma pasta de projeto organizada e versionada, normalmente hospedada no GitHub. Ele guarda os arquivos e o histórico de mudanças.

*Analogia:* uma pasta de trabalho compartilhada com registro do que mudou.

Este projeto, o GuardAI, está organizado em um repositório.

## Prompt

Um prompt é a mensagem que você escreve para o agente: seu pedido ou sua pergunta.

*Analogia:* é a sua fala em uma conversa. Contexto claro ajuda o agente a responder melhor.

## Contexto

Contexto é o que o agente considera durante a conversa: as instruções, os arquivos relevantes e o que você já disse.

*Analogia:* é a memória de curto prazo da conversa. Mais contexto útil pode levar a uma orientação mais precisa.

## AGENTS.md

É o arquivo que define as instruções do agente. O padrão aberto permite que diferentes harnesses leiam o arquivo e sigam as mesmas orientações.

*Analogia:* é a identidade e o manual de conduta do agente em um formato compartilhado.

## MCP

MCP vem de “Model Context Protocol”. É um padrão para conectar o agente a ferramentas e fontes de dados externas, como uma ferramenta de busca.

*Analogia:* é como uma tomada padrão: ferramentas e ambientes compatíveis podem se conectar por uma interface comum.

## LLM (Modelo de Linguagem)

LLM vem de “Large Language Model”, ou Modelo de Linguagem de Grande Escala. É a tecnologia de IA que entende e gera texto e pode estar por trás de um agente.

*Analogia:* é o “cérebro” que entende e gera linguagem; o harness é o ambiente, e o `AGENTS.md` define o papel que o agente deve exercer.
