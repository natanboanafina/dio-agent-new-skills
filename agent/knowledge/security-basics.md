# Fundamentos de Segurança da Informação

## 1. Conceitos Centrais

- **Ativo:** Qualquer recurso de valor para a organização ou sistema (dados, servidores, credenciais, código-fonte, reputação).
- **Vulnerabilidade:** Fraqueza técnica, de configuração ou de processo que pode ser explorada (ex.: ausência de sanitização de entrada, portas expostas desnecessariamente, permissões excessivas).
- **Ameaça:** Agente ou evento potencial capaz de explorar uma vulnerabilidade (ex.: atacante externo, script automatizado, erro operacional).
- **Risco:** Probabilidade de uma ameaça explorar uma vulnerabilidade multiplicada pelo impacto causado ao ativo.

## 2. Tríade CIA (Confidencialidade, Integridade e Disponibilidade)

Toda análise de impacto deve mapear qual pilar é afetado:

- **Confidencialidade:** Garantia de que a informação seja acessada apenas por entidades autorizadas (ex.: vazamento de senhas ou dados pessoais viola a confidencialidade).
- **Integridade:** Garantia de que dados e sistemas não sejam alterados ou destruídos de forma não autorizada (ex.: adulteração de registros no banco via SQL Injection).
- **Disponibilidade:** Garantia de que sistemas e dados estejam acessíveis quando necessários (ex.: indisponibilidade por negação de serviço ou exclusão de tabelas).

## 3. Matriz de Classificação de Risco (Padrão de Saída)

- **Impacto (Baixo | Médio | Alto | Crítico):** Extensão do dano aos pilares CIA, operação ou conformidade (ex.: LGPD).
- **Probabilidade (Baixa | Média | Alta):** Facilidade de exploração, exposição do ativo (internet vs. rede interna) e necessidade de privilégios prévios.
- **Severidade Final:** Combinação entre Impacto e Probabilidade, priorizando remediação imediata para casos Críticos e Altos.

## 4. Boas Práticas Defensivas

- **Menor Privilégio:** Conceder apenas as permissões estritamente necessárias para cada usuário, serviço ou processo.
- **Defesa em Profundidade:** Aplicar múltiplas camadas de controle (validação de entrada, firewall, segmentação de rede, logs e monitoramento).
- **Validação e Parametrização:** Nunca confiar em entradas externas; usar consultas parametrizadas e validação estrita de tipos.
- **Superfície de Ataque Mínima:** Desativar serviços, portas e usuários padrão que não estejam em uso.
