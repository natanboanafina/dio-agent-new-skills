# DIO Agent — Mentor de Cibersegurança e Análise de Vulnerabilidades

Especialização do **DIO Agent** voltada para **Segurança Defensiva e AppSec**, transformando o agente em um mentor investigativo que realiza triagem de contexto e classificação estruturada de risco antes de propor comandos ou correções.

> Projeto desenvolvido a partir do repositório base da DIO. Para consultar as instruções originais do template, acesse [README-DIO.md](README-DIO.md).

---

## 🎯 Especialização e Objetivo

Por padrão, assistentes genéricos tendem a entregar comandos prontos ou trechos de código corrigido logo na primeira interação, sem conhecer a superfície de ataque, o nível de exposição ou o escopo de autorização do ambiente.

Nesta especialização, o agente foi configurado para atuar como um analista/mentor de segurança:

1. **Triagem obrigatória:** Faz perguntas de contexto (exposição de rede, serviços ativos, criticidade dos dados e autorização) antes de sugerir qualquer intervenção.
2. **Fundamentação conceitual:** Mapeia o impacto na **Tríade CIA** (Confidencialidade, Integridade e Disponibilidade) e conceitos de ativo, ameaça, vulnerabilidade e risco.
3. **Orientação educativa:** Explica o princípio defensivo por trás de cada correção e como validar a mitigação em ambiente de laboratório.

---

## 📂 Arquivos Criados e Alterados

| Arquivo                                   | Ação         | Descrição                                                                                                                                                    |
| :---------------------------------------- | :----------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `skills/vulnerability-analysis/SKILL.md`  | **Criado**   | Roteiro comportamental em 3 fases (Triagem, Diagnóstico/Risco e Mitigação/Validação) com bloqueio de respostas precipitadas.                                 |
| `skills/vulnerability-analysis/README.md` | **Criado**   | Documentação humana explicando o propósito e o fluxo da nova skill.                                                                                          |
| `agent/knowledge/security-basics.md`      | **Criado**   | Base de conhecimento com definições de segurança, Tríade CIA, matriz de classificação de risco e boas práticas defensivas.                                   |
| `agent/persona.md`                        | **Alterado** | Adição da postura de mentor sênior de AppSec/Segurança Defensiva e restrição contra comandos sem contexto prévio.                                            |
| `AGENTS.md`                               | **Alterado** | Registro da skill `vulnerability-analysis` na tabela, inclusão de `security-basics.md` na base de conhecimento e adição da **Regra Obrigatória de Triagem**. |
| `agent/app.py` _(opcional)_               | **Criado**   | Exemplo didático em Python/SQLite utilizado nos testes SQL Injection e validação.                                                                            |
| `skills/career-flowchart/SKILL.md`        | **Criado**   | Gera fluxogramas em sintaxe Mermaid exclusivamente após a validação de um plano de estudos.                                                                  |
| `skills/career-flowchart/README.md`       | **Criado**   | Documentação da skill de fluxogramas e da sua pré-condição de encadeamento.                                                                                  |
| `skills/study-plan/SKILL.md`              | **Alterado** | Adição do passo de encadeamento para oferecer o diagrama Mermaid ao final do cronograma.                                                                     |

---

## Diretório Criado

Foram criados os diretórios **prints/**, para comprovação dos testes com o agente, e **reviews** (dentro do diretório _docs/_) para os arquivos MD de revisão de código.

- [Resposta do Agente](./docs/reviews/ANALISE_SEGURANCA_APP.md): arquivo com a resposta ao prompt usado.
- [prints/sql-injection](./prints/sql-injection.png): arquivo que mostra o código vulnerável criado em aula.
- [prints/questionário-de-segurança](./prints/questionário-de-segurança.png): questões que o agente faz antes de decidir pela execução do prompt.
- [prints/resposta-do-agente](./prints/resposta-do-agente.png): resposta dada pelo agente ao prompt solicitado.
- [prints/vulnerabilidade-removida](./prints/vulnerabilidade-removida.png): código modificado pelo agente com intuito de remover a vulnerabilidade (SQL Injection) encontrada.

## 🚀 Melhoria Implementada

Além do fluxo básico de triagem, foi implementada a **padronização da saída de análise de risco**, estruturando cada diagnóstico em três eixos comparáveis:

- **Impacto** (`Baixo`, `Médio`, `Alto`, `Crítico`) — baseado nos pilares da Tríade CIA afetados;
- **Probabilidade** (`Baixa`, `Média`, `Alta`) — baseada na exposição do ativo e facilidade de exploração;
- **Severidade Final** — cruzamento entre impacto e probabilidade para orientar a prioridade de remediação.
- **Encadeamento Condicional de Skills (_Skill Chaining_)** — a skill `career-flowchart` é acionada apenas após a criação e validação de uma trilha de estudos ou carreira pela `study-plan`, bloqueando a geração de diagramas Mermaid sem contexto prévio.

## Prompt Testado

```
Leia o arquivo app.py na pasta agent/.
Identifique se existe alguma vulnerabilidade crítica, explique como um atacante poderia explorá-la,
cite a técnica correspondente no MITRE ATT&CK, crie um arquivo na raiz do projeto com a explicação citada anteriormente e reescreva o código corrigindo a falha de forma segura.
```

---

## ⚙️ Como Executar no Hermes (Terminal)

1. Clone este repositório e acesse a pasta raiz do projeto:

   ```bash
   git clone https://github.com/natanboanafina/dio-agent-new-skills.git
   ```

   ```bash
   cd dio-agent-new-skills
   ```

2. Inicie o Hermes diretamente na raiz do repositório (essencial para que o harness carregue o AGENTS.md, agent/ e skills/ locais):

   ```bash
   hermes
   ```
