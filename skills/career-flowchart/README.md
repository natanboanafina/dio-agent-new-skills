# Career Flowchart Skill

Skill responsável por transformar planos de estudos e trilhas de carreira em fluxogramas visuais usando sintaxe **Mermaid**.

## Pré-requisito

Esta skill funciona em encadeamento (_skill chaining_): ela só é acionada **depois** que um plano de estudos ou trilha de carreira já foi gerado e validado na conversa (via `study-plan`).

## Fluxo

1. **Verificação de contexto:** Confirma se já existe um plano estruturado na conversa;
2. **Mapeamento de marcos:** Extrai módulos, pré-requisitos, trilhas paralelas e projetos práticos;
3. **Geração em Mermaid:** Constrói o diagrama (`flowchart TD`) com nós tipados e agrupados por fase;
4. **Orientação de uso:** Explica a leitura do fluxo e como renderizá-lo no GitHub, Obsidian ou Notion.
