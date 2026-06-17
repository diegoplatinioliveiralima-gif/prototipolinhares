# Base de Conhecimento — Sistemas Grupo Linhares
**Fonte:** 6 atas de reuniões (jun/2026) + 1 transcrição completa
**Projeto:** Automação da Esteira de Faturamento

---

## 1. PITOM (Python)
**Tipo:** Aplicativo de avaliação de seminovas
**Reunião:** 03/jun/2026 — Roberto Campos (Gestor Regional Seminovas)

### Função Principal
Plataforma para avaliar e captar motocicletas seminovas. Centraliza o registro fotográfico e a avaliação técnica inicial.

### Funcionalidades Detalhadas
- **Cadastro de avaliação:** Vendedor registra fotos (lateral, painel/quilometragem), placa e chassi. O app puxa automaticamente dados do veículo pela placa.
- **Referências de preço:** Fornece Tabela FIPE e "Tabela Python" (preço médio de compra praticado na plataforma em todo o Brasil).
- **Avaliação online:** Avaliador insere valor final e comentários técnicos. Validação final do preço ocorre presencialmente na loja.
- **Status de negociação:** Aceito (negociação fechada), Recebido (moto entregue e paga), Perdido (negociação não concretizada), Anunciar para repasse (fora do perfil da loja, destinada a parceiros).
- **Relatórios:** Exportação de dados com filtros por vendedor, período e status. Permite monitorar negociações pendentes e captações não fechadas.

### Limitações / Gaps
- Não possui integração com Bússola ou Linx — dados são redigitados manualmente.
- Avaliação online é apenas referência; validação final exige presença física.
- Sem gestão de estoque, margens ou preparação.

### Integrações Atuais
- Nenhuma integração sistêmica com outros sistemas do grupo.
- Possibilidade futura de integrar com Bússola para envio automático de dados básicos (cliente, veículo, tabela FIPE) ao dar "Recebido".

### Dados Importantes
- Meta mensal: ~150 motos para vender, necessário captar 160-170.
- Exemplo maio/2026: 916 motos avaliadas → 126 captadas (regional Norte).

---

## 2. BÚSSOLA
**Tipo:** Sistema de gestão operacional de seminovas
**Reunião:** 03/jun/2026 — Roberto Campos

### Função Principal
Gerenciamento completo do ciclo de vida de motos seminovas: documentação de compra (Avalia), margens de lucro, preparação/oficina, estoque e venda.

### Funcionalidades Detalhadas

#### Documento "Avalia" (Compra)
- Registra: vendedor, dados do cliente (nome, celular, email, RG, CPF, nascimento, dados bancários, endereço), modelo da moto, tipo de avalia (trade-in de nova, trade-in de seminova, compra pura).
- Documentação anexada: CNH, documento da moto, termo de quitação, termo de responsabilidade, cartão de autógrafo, termo de pagamento, consultas Detran.
- Cálculo automático: valor de compra + custos de preparação + transferência = custo total. Comparação com FIPE (% de FIPE).
- Regra de negócio: margem ideal ≥ 10-12%. Não se vende abaixo da FIPE.

#### Gestão de Estoque
- **Stock Linx:** Importa dados de estoque do Linx automaticamente. Avaliador confirma dados (FIPE, cor, ano) e dá entrada no estoque Bússola.
- **Status de moto:** Aguardando faturamento, Disponível para venda, Em preparação, Jurídica, Moto com cliente (empréstimo até nova chegar), Pré-venda, Recepcionada.
- Filtros por regional, loja, família, modelo e status.

#### Preparação / Oficina
- Painel dedicado: agendamento, previsão de conclusão, acompanhamento de prazos.
- Controle custo real vs. orçado — sinaliza em vermelho quando custo excede o previsto.
- Autorização de serviços pelo gerente regional (campo OS - autorizo sim/não).

#### Catálogo do Vendedor
- Visualização de motos disponíveis com fotos, dados e margens.
- Simulação de venda: vendedor vê como o preço impacta margem e comissão.
- Reserva de moto: prazo oficial 24h (na prática ~48h, gestão manual).
- Compartilhamento via WhatsApp.

#### Processo de Venda
- Registro: comprador (nome, email, RG, CPF), valor de venda, entrada, banco, garantia, emplacamento, documentos.
- Fluxo pós-venda: Bússola → Administrativo replica no Linx → Proposta Linx volta → Vendedor anexa no Via Nuvem → Faturamento em Fortaleza. **4 processos para faturar uma moto.**

#### Painéis Gerenciais
- Painel de vendas: quantidade vendida, faturamento total, ticket médio compra/venda, venda vs. FIPE, venda vs. compra, lucro bruto, lucro médio/moto, margem %, custo preparação total e médio/moto.
- Painel de captação: motos captadas, valor, ticket médio, % FIPE, custo estoque.
- Visão por regional e por loja individual.
- **Único sistema com visão gerencial completa de seminovas** — Linx não oferece esses indicadores.

### Limitações / Gaps
- **Não é homologado oficialmente pelo grupo** — usado apenas por seminovas.
- Duplicidade obrigatória: tudo que entra no Bússola precisa ser replicado no Linx para faturamento.
- No Ceará, usado exclusivamente para seminovas. Bahia pode usar para novas.
- Reserva não expira automaticamente em 24h como deveria.

### Integrações Atuais
- **Linx → Bússola:** Importação automática de dados de estoque (Stock Linx).
- Sem integração com Pitom, Syonet, Fandi ou outros.

### Dados Importantes
- Exemplo maio/2026 (Regional Norte): 145 motos vendidas, faturamento R$ 2.315k, ticket médio venda R$ 16.079, lucro bruto R$ 254k, margem 10,96%, custo preparação médio R$ 859/moto (5%).

---

## 3. SYONET (CRM)
**Tipo:** CRM de vendas e marketing
**Reuniões:** 03/jun/2026 — Marcos Santana (Marketing) + Anelita (Operacional)

### Função Principal
CRM para gestão de leads, funil de vendas e campanhas de marketing. Sistema central de relacionamento com o cliente.

### Funcionalidades Detalhadas

#### Módulo de Campanhas (Marketing)
- Disparos de SMS com filtros por tipo de evento e intervalos de datas.
- Usabilidade complexa e pouco intuitiva para definição de critérios.
- Módulo de gestão para extrair listagens e relatórios de ações.
- Pouco utilizado — equipe prefere ferramentas internas alternativas.

#### Integração de Leads Digitais
- Integração nativa com Facebook.
- Integração com AutoForce e Agência Um via My Honda.
- Leads digitais organizados por origem de mídia (internet, Facebook).

#### Funil de Vendas (4 etapas)
1. Novo Cliente
2. Oportunidade
3. Negociação
4. Fechamento
- **Problema crítico:** Estrutura excessiva e gera retrabalho — cada etapa exige novo cadastro/ação repetitiva.
- Clientes que não fecharam permanecem em "Fechamento" quando deveriam estar em "Negociação".

#### Cadastro
- Não realiza críticas automáticas de duplicidade (CPF/telefone).
- Múltiplos vendedores podem registrar o mesmo cliente.
- Sob pressão por volume, registros feitos de forma incompleta ou com erros.

### Problemas Críticos Identificados
1. **70% de erro na base de dados** — falta de integração entre sistemas gera dados incorretos/"lixo".
2. **Duplicidade cadastral:** Sem validação de CPF/telefone existente.
3. **Distorção de métricas:** Sistema não permite atualizar facilmente o interesse de compra (ex: consórcio → moto nova). Metas e taxas de conversão ficam distorcidas.
4. **Consórcio contamina conversão:** Clientes antigos de consórcio contemplados aparecem como novas vendas, inflando taxa de conversão.
5. **Sem visibilidade de trade-in:** Impossível identificar negociações com troca de usado sem auditoria manual evento por evento.
6. **Status de leads inadequados:** Faltam opções como "cliente parou de falar". Opções existentes (ex: "sem contato") inflam negativamente métricas de performance.
7. **Sem WhatsApp nativo:** Obriga vendedores a usar WhatsApp pessoal, perdendo centralização da inteligência de vendas.
8. **Campos redundantes:** Processo para mover cliente até agendamento exige preencher campos desnecessários para a etapa.
9. **Erros cascata:** Cadastros incorretos no Syonet são replicados como erros na integração com Linx.

### Integrações Atuais
- Facebook (nativa)
- AutoForce / Agência Um via My Honda
- Linx (com problemas — erros de cadastro propagam)

### Integrações Ausentes
- WhatsApp (usa Suri externamente, sem integração)
- Bússola / Pitom
- Relatórios cruzados confiáveis

### Dados Importantes
- Equipe exporta dados para Excel para contornar limitações de análise.
- Números do Syonet frequentemente divergem de análises feitas no Python (Pitom).
- 1.726 registros de eventos em ~5 meses (exemplo filtro jan-jun/2026).

---

## 4. LINX (ERP/DMS)
**Tipo:** ERP homologado Honda — sistema de faturamento oficial
**Reunião:** 09/jun/2026 — Amanda Duarte (Operacional), João Benevides

### Função Principal
Cadastro de clientes, acesso a estoque e elaboração de propostas de faturamento. Sistema homologado para emissão de NF.

### Funcionalidades Detalhadas

#### Cadastro de Cliente
- Chave principal: CPF.
- Dados obrigatórios para NF: nome completo, CPF, data de nascimento, telefone, email, endereço.
- Dados de cônjuge não são exigidos no Linx (apenas em financiamento/consórcio via Fandi).

#### Proposta de Venda
- Geração centralizada e manual.
- Vendedor negocia → pagamento no caixa → responsável insere dados no sistema (chassi, forma de pagamento, observações).
- Permite lançamentos variados: adiantamentos, brindes, emplacamentos.

#### Fluxo de Venda Integrado
1. Atendimento inicial no Syonet
2. Aprovação de financiamento no Fandi (se necessário)
3. Dados inseridos no Linx para proposta de faturamento
4. Informações/documentos transferidos para Via Nuvem
5. Via Nuvem encaminha para faturamento em Fortaleza

### Limitações / Gaps
- **Sistema permissivo:** Aceita qualquer valor inserido, independente da política comercial ou preço da moto. Sem críticas automáticas.
- **Validação real só no Via Nuvem:** Equipe verifica conformidade com políticas da empresa apenas nessa etapa.
- **Conferência manual constante:** Necessário comparar manualmente com tabela de preços (Excel) para evitar vendas abaixo do permitido.
- **Sem indicadores gerenciais de seminovas:** Apenas entrada de compra, venda e margem bruta. Sem custo de preparação, FIPE, etc.
- **Risco operacional:** Erros podem gerar prejuízos financeiros ou retrabalho completo do processo.

### Integrações Atuais
- Syonet → Linx (com propagação de erros)
- Bússola → Linx (importação de estoque unidirecional)
- Via Nuvem (recebe proposta para faturamento)

### Papel no Fluxo
- **É a "fonte da verdade" para faturamento** — todos os outros sistemas precisam replicar dados nele.
- Para seminovas: 4 passos (Bússola → Linx → Proposta volta → Via Nuvem → Faturamento).

---

## 5. IHS (Honda Consórcio)
**Tipo:** Sistema oficial Honda para gestão de consórcios
**Reunião:** 09/jun/2026 — Suyanie Teixeira, Yohana Maria, Mônica Avelino

### Função Principal
Gestão oficial de consórcios Honda: vendas de cotas, lances, contemplação, boletos.

### Funcionalidades Detalhadas

#### Operações Principais
- Aquisição de cotas de consórcio.
- Consulta de CPF para histórico de lances (últimas 3 assembleias).
- Registro de ofertas de lance.
- Geração de protocolo pós-lance.
- Emissão de boleto para cliente contemplado.

#### Fluxo de Consórcio
1. Venda da cota no IHS
2. Recebimento de adiantamento no Linx
3. Formação de borderô (agrupamento e pagamento à Honda) — replicação manual entre sistemas.

#### Comissionamento
- Concessionária recebe comissão até a 5ª parcela do consórcio.
- Manutenção da carteira ativa é vital para garantir comissionamento.

### Limitações / Gaps
- **Sem relatórios gerenciais automáticos:** Consultas individuais por CPF ou exportação de PDFs por loja, validados manualmente por analista.
- **Gestão de contemplação via planilhas:** Sigma não tem funcionalidade para essa etapa.
- **Integração com Sigma depende de desenvolvedor:** Sincronização de dados (ex: pagamentos de boletos) requer intervenção técnica.

### Integrações Atuais
- IHS → Sigma (via desenvolvedor — sincronização de pagamentos)
- IHS → Fandi (integração de dados de propostas do Banco Honda)
- IHS → Apolo (retorno de informações pós-faturamento)
- **API confirmada** (conforme mapeamento anterior do projeto)

---

## 6. SIGMA (CRM Consórcio)
**Tipo:** CRM para gestão de carteira de consórcios
**Reunião:** 09/jun/2026 — Suyanie Teixeira, Yohana Maria

### Função Principal
CRM para gerenciar carteira ativa de clientes de consórcio (~35.000 clientes).

### Funcionalidades Detalhadas

#### Gestão de Carteira
- Monitoramento de inadimplentes, preventivos e pré-cancelados.
- Painéis gerenciais: indicadores de qualidade (CNH Premium), retenção, cancelamento por região e loja.
- Carteiras atribuídas por colaborador.

#### Operações
- Registro de status: promessas de pagamento, tentativas de contato, desistências.
- Foco em retenção para garantir comissionamento (até 5ª parcela).
- Gestão de cotas de reposição e clientes com >30% amortizado.

### Limitações / Gaps
- **Sem gestão de contemplação:** Processo feito via planilhas externas.
- **Sem integração com WhatsApp/Suri ou discadores:** Operam independentemente.
- **Checagem de vendas via planilhas:** Qualificação pós-venda usa planilhas após importação do Linx (sem CRM dedicado para essa etapa).
- **Homologação Honda não confirmada:** Necessário verificar se Sigma possui homologação oficial.

### Integrações Atuais
- Sigma ← IHS (sincronização via desenvolvedor)
- Sigma ← Linx (importação de dados para checagem — manual via planilhas)

### Dados Importantes
- ~35.000 clientes na carteira ativa.

---

## 7. FANDI (Integrador Financeiro)
**Tipo:** Integrador de propostas de financiamento
**Reunião:** 10/jun/2026 — Izabele Conde

### Função Principal
Consolida propostas de financiamento para 7 bancos parceiros, automatizando o envio e eliminando redigitação manual.

### Funcionalidades Detalhadas

#### Bancos Parceiros
Banco Honda, PAN, Bradesco, Santander, C6, BV, Autobank.

#### Processo de Cadastro (4 etapas)
1. Local de venda + tipo de veículo (novo/seminovo)
2. Dados do cliente
3. Informações do veículo
4. Condições de venda

#### Segurança e Controle
- **Campos bloqueados para vendedores:** C2 (retorno financeiro/comissão) e SPF (Seguro Prestamista) — garante rentabilidade e conformidade.
- **Produtos automáticos:** Cashback, créditos para emplacamento — calculados automaticamente sobre valor do veículo.
- **Pré-recusa:** Leitura prévia de CPF identifica crédito negado antes de enviar para mesa de análise.

#### Estratégia de Vendas
- **Vendedores:** Acesso restrito apenas ao Banco Honda (prioriza market share).
- **FENAI (equipe financeira):** Acesso aos demais bancos — segunda passagem para fichas recusadas no Banco Honda.
- **Mesa de resgate:** 5 pessoas dedicadas a retrabalhar propostas recusadas em todos os bancos.
- **Variação regional:** Ceará centraliza na FENAI; Bahia libera bancos para vendedores (maior concorrência local).

#### Permissões
- Perfis: gerente (visão global), consultor (operação própria), mesa FENAI.
- Parametrização por perfil.

#### Tabelas Financeiras
- Gerencia integração de tabelas por grupos de modelos (CG, Bros, XRE).
- Atualizações regulares quando há alterações de taxas no IHS.

### Limitações / Gaps
- **Sem "Venda Digital" Honda:** Recurso de precificação com farol de probabilidade de aprovação ainda não disponível no Fandi.
- Possibilidade de integração via API a ser explorada (reunião com equipe técnica do Fandi agendada).

### Integrações Atuais
- Fandi → IHS (integração direta de dados com Banco Honda)
- Fandi → Apolo (retorno de informações pós-faturamento)
- Fandi → 7 plataformas bancárias (envio automático de propostas)

### Contrato
- Baseado em pacote de volume de passagens. Volume atual não excede limite contratado.

---

## 8. VIA NUVEM
**Tipo:** Sistema de workflow de aprovação e emplacamento/registro
**Fonte:** Mencionado em múltiplas reuniões (Linx Loja, Bússola & Pitom)

### Função Principal
Centraliza o fluxo de aprovação de propostas e encaminha para faturamento em Fortaleza.

### Papel no Fluxo
- Recebe proposta do Linx anexada pelo vendedor.
- Equipe verifica conformidade com políticas comerciais (validação real).
- Encaminha processo aprovado para faturamento.

### Observação
- É o ponto de validação real do processo — Linx é permissivo e aceita qualquer valor.

---

## 9. WHATSAPP
**Tipo:** Canal de comunicação com cliente
**Fonte:** Mencionado em reuniões Syonet e IHS/Sigma

### Situação Atual
- Vendedores usam WhatsApp pessoal para relacionamento com clientes.
- Consórcio usa plataforma Suri (discador/WhatsApp), sem integração com Sigma.
- Bússola permite compartilhamento de catálogo via WhatsApp (funcionalidade nativa).

### Gaps
- Sem integração nativa no Syonet para disparos em massa (lista de transmissão).
- Inteligência de vendas descentralizada — conversas ficam no celular pessoal do vendedor.

---

## RESUMO DE PROBLEMAS TRANSVERSAIS

### 1. Duplicidade de Dados
- Mesmos dados cadastrados em múltiplos sistemas (Pitom → Bússola → Linx → Via Nuvem).
- Seminovas: 4 processos para faturar uma moto.
- Consórcio: dados replicados entre IHS, Sigma e Linx manualmente.

### 2. Falta de Integração
- Pitom ↔ Bússola: sem integração.
- Syonet ↔ Linx: integração com propagação de erros.
- Sigma ↔ WhatsApp/Suri: sem integração.
- IHS ↔ Sigma: depende de desenvolvedor.

### 3. Qualidade de Dados
- 70% de erro na base do Syonet.
- Cadastros incompletos por pressão de volume.
- Sem validação de duplicidade de CPF no Syonet.
- Erros do Syonet propagam para Linx.

### 4. Processos Manuais
- Conferência manual de preços (Linx vs. tabela Excel).
- Gestão de contemplação de consórcio via planilhas.
- Checagem de vendas pós-venda via planilhas.
- Relatórios do IHS extraídos como PDF e conferidos manualmente.

### 5. Limitações de Gestão
- Linx não oferece indicadores gerenciais de seminovas (obriga uso do Bússola).
- Syonet com funil rígido e métricas distorcidas.
- Sem visibilidade de trade-in no Syonet.

---

## MAPA DE INTEGRAÇÕES EXISTENTES

```
Pitom ──(manual)──→ Bússola ──(manual)──→ Linx ──→ Via Nuvem ──→ Faturamento
                     Linx ──(auto)──→ Bússola (Stock Linx)
Facebook ──(auto)──→ Syonet ──(erro)──→ Linx
AutoForce/MyHonda ──→ Syonet
Fandi ──(auto)──→ IHS / Banco Honda / 6 bancos
IHS ──(dev)──→ Sigma
Fandi ──(auto)──→ Apolo
```

---

## PRÓXIMOS PASSOS IDENTIFICADOS NAS REUNIÕES

1. **Avaliar integração Pitom ↔ Bússola** (Diego) — possibilidade de Bússola absorver funcionalidades do Pitom.
2. **Investigar dores operacionais Syonet** (Diego) — necessidades específicas da equipe.
3. **Corrigir duplicidade CPF no Syonet** (Diego) — evitar distorção de conversão.
4. **Integrar Pitom e Syonet** (Diego) — eliminar divergência de dados.
5. **Atualizar status de leads no Syonet** (Diego) — novas opções mais assertivas.
6. **Verificar parametrização Linx** (equipe TI) — cumprir políticas comerciais automaticamente.
7. **Consultar analista Anderson** (Rose) — automações entre Sigma e IHS.
8. **Verificar homologação Sigma pela Honda** (Rose).
9. **Reunião técnica com equipe Fandi** (Izabele) — possibilidades de integração via API.
10. **Receber ficha exemplo IHS** (Izabele → Rose → Diego) — estrutura de dados Fandi-IHS.
