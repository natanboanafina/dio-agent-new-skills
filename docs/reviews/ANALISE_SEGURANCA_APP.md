# Análise de segurança — `agent/app.py`

## Resultado

Foi confirmada uma vulnerabilidade de **injeção SQL** na função `fazer_login` (`agent/app.py`). A consulta era montada por interpolação direta dos valores de usuário e senha na instrução SQL, permitindo que a entrada fosse interpretada como parte da consulta, em vez de apenas como dado.

**Classificação:** CWE-89 — Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection').

## Como poderia ser explorada

Um atacante que consiga fornecer valores ao formulário ou à chamada de `fazer_login` pode inserir caracteres e expressões SQL nos campos de login para alterar a condição consultada. Isso pode fazer a verificação retornar um registro sem conhecer uma senha válida e, assim, contornar a autenticação. O impacto posterior depende das ações que o programa libera após o login; esse arquivo, isoladamente, só retorna uma mensagem de acesso permitido ou negado.

O ambiente informado é restrito à rede local. Não foi identificado neste arquivo um servidor, endpoint ou outro mecanismo que exponha a função remotamente; portanto, o caminho de exploração remota não está confirmado. A possibilidade depende de como a função é chamada no restante do sistema.

## MITRE ATT&CK

**T1210 — Exploitation of Remote Services** é o mapeamento aplicável se a função estiver acessível por um serviço remoto dentro da rede local. O arquivo analisado não comprova essa exposição, então essa associação é condicional. Não classifico como T1190 (Exploit Public-Facing Application), pois o contexto informado não indica exposição pública à internet.

Referências:

- MITRE ATT&CK T1210: https://attack.mitre.org/techniques/T1210/
- CWE-89: https://cwe.mitre.org/data/definitions/89.html

## Impacto e risco

- **Confidencialidade:** pode ser afetada se o login liberar acesso a dados protegidos.
- **Integridade:** pode ser afetada se a sessão autenticada permitir alterar dados; isso não é demonstrado por este arquivo.
- **Disponibilidade:** nenhum impacto direto foi demonstrado no código analisado.
- **Impacto potencial:** alto, por permitir contornar a autenticação.
- **Probabilidade:** média no contexto informado; a exploração exige alcançar a entrada da função, e o meio de acesso não foi identificado.
- **Severidade final:** alta, com os dados disponíveis. Não há evidência suficiente para classificar como crítica, especialmente porque não foi constatada exposição remota nem o impacto das funcionalidades posteriores ao login.

## Correção aplicada

A consulta agora usa parâmetros (`?`) e os valores são enviados separadamente ao SQLite. Assim, entradas com sintaxe SQL são tratadas como valores literais e não alteram a estrutura da consulta. A função também rejeita valores que não sejam texto e fecha a conexão mesmo se a consulta falhar.

A suíte foi executada após a correção: os cinco testes passaram, incluindo tentativas de alterar a consulta tanto pelo usuário quanto pela senha.
