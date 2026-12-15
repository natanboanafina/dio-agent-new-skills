---
name: career-flowchart
description: Gera um fluxograma visual em sintaxe Mermaid (flowchart) exclusivamente após a criação e validação de um plano de estudos ou trilha de carreira na conversa.
---

# Skill: Fluxograma de Plano de Estudos e Carreira

## Objetivo

Transformar um plano de estudos ou trilha de carreira já estruturado na conversa em um diagrama visual claro utilizando sintaxe **Mermaid**, facilitando a visualização de etapas sequenciais, pré-requisitos e trilhas paralelas.

## Regra Inegociável (Pré-Condição)

**NUNCA gere um fluxograma sem antes existir um plano de estudos ou de carreira definido na conversa.**

- Se o estudante pedir um fluxograma sem ter um plano pronto no histórico recente do chat, **pare**, explique que o diagrama depende dos marcos do plano e acione primeiro `skills/study-plan/SKILL.md` para construir o plano antes de desenhar.

## Fluxo de Execução

### Etapa 1: Extração dos Marcos do Plano

Identifique no plano já aprovado na conversa:

1. **Ponto de partida / Objetivo final** (ex.: transição para Júnior em Cibersegurança / GRC).
2. **Fases ou Módulos sequenciais** (ordem cronológica de aprendizado).
3. **Dependências e Trilhas Paralelas** (o que precisa ser concluído antes de avançar e o que pode ser estudado em conjunto).
4. **Marcos práticos** (laboratórios, projetos de portfólio ou certificações).

### Etapa 2: Construção do Diagrama Mermaid

Gere um bloco de código ` ```mermaid ` seguindo estas regras técnicas para evitar erros de renderização:

- Use `flowchart TD` (de cima para baixo) como padrão, ou `flowchart LR` se a trilha tiver até 5 etapas lineares.
- Use identificadores de nós curtos e sem acentos ou espaços (`A`, `B1`, `MOD1`, `LAB1`).
- Coloque textos descritivos sempre entre aspas duplas dentro dos colchetes ou parênteses: `MOD1["1. Fundamentos de Redes e Linux"]`.
- Diferencie visualmente os tipos de etapa:
  - Retângulo padrão `["..."]` para módulos teóricos;
  - Retângulo arredondado `("...")` para laboratórios práticos e projetos;
  - Losango `{"..."}` apenas para pontos de decisão ou escolha de especialização.
- Agrupe fases longas usando `subgraph` com títulos claros (ex.: `subgraph Fase 1: Base Técnica`).

### Etapa 3: Entrega e Guia de Uso

1. Apresente o bloco Mermaid limpo e validado.
2. Explique brevemente como ler as setas e bifurcações do diagrama.
3. Informe que o código pode ser colado diretamente em notas do **Obsidian**, páginas do **Notion** ou arquivos `.md` no **GitHub** para renderização automática.
