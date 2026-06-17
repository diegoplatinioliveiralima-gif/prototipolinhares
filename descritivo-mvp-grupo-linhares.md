# Interface Única de Vendas — Grupo Linhares
## Descritivo do Projeto MVP

---

### 1. Contexto

O Grupo Linhares é uma rede de concessionárias Honda com operação em múltiplas regionais (Ceará e Bahia). Sua jornada comercial — do cadastro do lead até a entrega do veículo — depende hoje de 9 sistemas independentes que não se comunicam entre si: SYONET (CRM), LINX (ERP), PITOM (avaliação de seminovos), BÚSSOLA (gestão de seminovos), FANDI (financiamento), HOLMES (workflows de aprovação), IHS (consórcio Honda), SIGMA (CRM consórcio) e ferramentas auxiliares.

O diagnóstico realizado na unidade de Itapipoca mapeou todos os cenários de venda (à vista, financiamento, consórcio, com e sem veículo de entrada) e revelou que o problema raiz não é a quantidade de sistemas, mas a redundância na arquitetura e a natureza manual e repetitiva dos processos. Aproximadamente 70% do tempo do vendedor é consumido alimentando sistemas internos, não vendendo.

Números do diagnóstico: 9 sistemas em operação, o mesmo cliente cadastrado até 4 vezes, 20 etapas manuais até faturar, 5 fluxos de venda distintos, 70% do tempo gasto em sistemas e zero integrações entre eles.

---

### 2. Descrição do Projeto

O projeto consiste no desenvolvimento de uma **Interface Única de Vendas** — uma aplicação web que atua como camada orquestradora de toda a jornada comercial do Grupo Linhares. A Interface Única não substitui os sistemas homologados (Linx, Fandi, IHS); ela os conecta por API nos bastidores, permitindo que o vendedor opere em uma única tela do início ao fim da venda.

A análise de aderência realizada sobre 48 requisitos distribuídos em 7 processos demonstrou que nenhum dos 8 sistemas atuais atende ao quadrante "Interface Única de Vendas" acima de 40%. A recomendação é desenvolver uma solução dedicada, absorvendo as funções do Bússola (gestão de seminovos) e do Pitom (avaliação de veículos), que serão eliminados.

A arquitetura proposta se sustenta em três âncoras: CRM (leads e funil), ERP (banco mandatário — Linx) e Workflow (automações — Holmes), com comunicação exclusivamente via API.

---

### 3. Escopo do MVP

O MVP concentra os 3 processos de maior impacto imediato na operação, organizados em 3 sprints quinzenais (6 semanas), totalizando 108 story points e 33 tasks.

#### Sprint 1 — Fundação + Cadastro Unificado (Semanas 1–2 · 34 pts · 12 tasks)

Entrega o alicerce técnico da aplicação e resolve a dor mais crítica: a qualidade cadastral.

**Backend:** setup do projeto (monorepo, CI/CD, Docker), schema do banco de dados (clientes, veículos, vendedores, filiais), autenticação (JWT com roles e refresh token), API de Clientes (CRUD com busca por CPF e deduplicação automática), validação de CPF via Receita Federal.

**Frontend:** design system com componentes base, layout principal (sidebar, header, navegação), tela de cadastro com auto-preenchimento por CPF e indicação visual de duplicidade, tela de login com autenticação e redirecionamento.

**Entregáveis:** sistema base funcional (login + cadastro + validação de CPF), ambiente de homologação acessível para testes.

**Dor que resolve:** taxa de erro cadastral de 70% → menos de 5%, eliminação de cadastros duplicados entre vendedores.

#### Sprint 2 — Catálogo + Proposta + API Linx (Semanas 3–4 · 38 pts · 11 tasks)

Entrega o fluxo completo de venda à vista, da seleção do veículo ao envio automático para o ERP.

**Backend:** API de Veículos (CRUD, catálogo 0km, filtros), API de Propostas (cálculos, descontos, geração de PDF), integração com Linx (envio de proposta via API REST), sincronização com Linx (polling de status com retry).

**Frontend:** catálogo de motos (grid com filtros, abas novos/seminovos), tela de proposta com cálculos em tempo real, geração de PDF da proposta no client-side, fluxo de venda à vista como wizard completo.

**Dependências externas:** credenciais da API Linx (a ser fornecido pelo Grupo Linhares), documentação dos endpoints Linx.

**Entregáveis:** fluxo de venda à vista ponta a ponta funcional.

**Dor que resolve:** passos para faturar de 4 → 1, eliminação da redigitação manual de dados.

#### Sprint 3 — Integração Fandi + Release MVP (Semanas 5–6 · 36 pts · 10 tasks)

Adiciona simulação de financiamento e coloca o MVP em produção com piloto real.

**Backend:** integração com Fandi (envio de proposta e simulação de condições), suporte multi-banco (propostas simultâneas para diferentes instituições), acompanhamento de status em tempo real (webhook/polling).

**Frontend e Release:** tela de financiamento com simulador e comparativo entre bancos, fluxo de venda com financiamento como extensão do wizard, testes end-to-end dos fluxos completos, deploy em produção (setup e migração), treinamento (manual de uso e sessão piloto).

**Dependências externas:** credenciais da API Fandi, acesso ao sandbox Fandi para testes.

**Entregáveis:** MVP em produção, piloto com 5 vendedores na filial de Fortaleza.

**Dor que resolve:** eliminação da troca de sistema para simular financiamento, redigitação de dados do cliente de 5x → 1x.

---

### 4. O que fica fora do MVP

O MVP deliberadamente não inclui: pipeline kanban de 8 etapas, terminal de pagamentos (PIX, cartão), gestão completa de seminovos (absorção total do Bússola), integração com IHS (consórcio), OCR de documentos, dashboard gerencial, aplicativo mobile, operação multi-filial completa e automações de cadência comercial. Estas funcionalidades estão planejadas nas Releases 2, 3 e 4 do roadmap completo de 24 semanas.

---

### 5. Resultado esperado após o MVP

Ao final das 6 semanas, o vendedor abre a Interface Única, cadastra o cliente informando o CPF (com validação e deduplicação automática), seleciona a moto no catálogo, monta a proposta comercial, simula o financiamento via Fandi, e envia tudo ao Linx para faturamento — tudo em uma tela, sem trocar de sistema.

Impacto mensurável: sistemas acessados pelo vendedor de 5 → 1, passos para faturar de 4 → 1, erro cadastral de 70% → menos de 5%, redigitação de dados de 5x → 1x.

---

### 6. Princípios da Solução

**Orquestrar, não substituir.** A Interface Única não substitui Linx, Fandi ou IHS. Ela os orquestra nos bastidores via API, mantendo cada sistema em sua função homologada.

**Qualidade na origem.** Validação de dados no momento do cadastro — CPF, deduplicação, campos obrigatórios. O erro não propaga porque não existe.

**Mobile-first.** Vendedores operam no salão. A solução deve funcionar em tablet e celular com a mesma eficiência do desktop.

**Multi-filial desde o dia 1.** A arquitetura suporta permissões, visões e regras por filial desde a fundação.

**Dados confiáveis.** Uma única fonte de verdade para métricas de vendas. Bússola e Pitom deixam de existir como fontes paralelas de dados.

**Evolução incremental.** MVP com 3 processos críticos. Funcionalidades adicionais entram em fases seguintes conforme validação do piloto.

---

### 7. Premissas e Dependências

Para que o cronograma de 6 semanas seja viável, são premissas: disponibilização das credenciais e documentação das APIs Linx e Fandi pelo Grupo Linhares antes do início do Sprint 2, acesso ao sandbox do Fandi para testes antes do Sprint 3, designação de 5 vendedores para o piloto na filial de Fortaleza, e ponto focal técnico no Grupo Linhares para validação de regras de negócio durante o desenvolvimento.

---

*Projeto: Interface Única de Vendas — Grupo Linhares*
*Elaboração: Solfy Tecnologia*
*Data: Junho/2026*
