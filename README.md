# Dashboard Executivo - Empacadora MG

**Simulação de Viabilidade Financeira para Implantação de Empacadora em Minas Gerais**

---

## 📋 Visão Geral

Este projeto fornece uma solução completa de análise financeira para simular a implantação de uma empacadora (emplacadora) em Belo Horizonte, Minas Gerais. O dashboard permite simulações rápidas e interativas, mostrando indicadores-chave como custo fixo, margem, break-even, lucro por cenário e análise de sensibilidade.

### Entregáveis

1. **Planilha Excel** (`Empacadora_Dashboard.xlsx`) - Versão estática com abas de Inputs, Cálculos e Dashboard
2. **Aplicação Web Streamlit** (`app_dashboard.py`) - Versão interativa com simulações em tempo real
3. **README** - Este arquivo com instruções de uso

---

## 🎯 Objetivo

Permitir que gestores e investidores:
- Simulem diferentes cenários de volume e custos
- Identifiquem o break-even operacional
- Analisem a sensibilidade de preço e volume
- Tomem decisões informadas sobre a implantação

---

## 📊 Dados Base (Defaults)

### Preço e Custo
| Item | Valor |
|------|-------|
| Preço médio de venda (R$/par) | R$ 85,00 |
| Custo variável (R$/par) | R$ 36,00 |
| **Margem unitária** | **R$ 49,00** |

### Estrutura Fixa Mensal

#### Imóvel (50 m²)
- Aluguel: R$ 2.000,00
- IPTU proporcional: R$ 150,00
- Condomínio: R$ 150,00
- **Subtotal: R$ 2.300,00**

#### Pessoal (1 funcionário)
- Salário base: R$ 1.800,00
- Encargos/provisões (70%): R$ 1.260,00
- **Subtotal: R$ 3.060,00**

#### Operacionais
- Energia: R$ 350,00
- Água: R$ 120,00
- Internet: R$ 120,00
- Telefonia/WhatsApp Business: R$ 80,00
- **Subtotal: R$ 670,00**

#### Administrativos
- Contabilidade (Simples): R$ 350,00
- Sistema/software/emissões: R$ 150,00
- Material escritório/limpeza: R$ 150,00
- **Subtotal: R$ 650,00**

#### Outros Fixos
- Campo editável: R$ 0,00

### Custo Fixo Total Esperado
**~R$ 6.680,00/mês** (soma dos subtotais acima)

### Break-even Esperado
**~137 pares/mês** (custo fixo ÷ margem unitária = 6.680 ÷ 49)

---

## 🔧 Inputs Editáveis

### Dados Base
- **Preço (R$/par)**: Preço de venda por par de placas
- **Custo variável (R$/par)**: Custo direto de produção
- **Volume (pares/mês)**: Quantidade a produzir (slider + campo numérico)

### Custos Fixos (Todos editáveis)
- **Aluguel, IPTU, Condomínio**: Custos de imóvel
- **Salário e Encargos (%)**: Custo de pessoal
- **Energia, Água, Internet, Telefone**: Custos operacionais
- **Contabilidade, Software, Materiais, Outros**: Custos administrativos

### Impostos e Taxas (Opcional)
- **Imposto sobre faturamento (%)**: Toggle ON/OFF + campo %
- **Taxa de cartão (%)**: Toggle ON/OFF + campo %

---

## 📐 Cálculos Obrigatórios

### Demonstração de Resultado

```
Receita bruta                    = Volume × Preço
(-) Custo variável total         = Volume × Custo variável
= Margem bruta                   = Receita - Custo variável
(-) Imposto sobre faturamento    = % × Receita (se ativo)
(-) Taxa de cartão               = % × Receita (se ativo)
= Margem de contribuição         = Margem bruta - Impostos - Taxas
(-) Custo fixo total             = Soma de todos os fixos
= LUCRO/PREJUÍZO                 = Margem contribuição - Custo fixo
```

### Indicadores Operacionais

| Indicador | Fórmula |
|-----------|---------|
| Margem unitária (R$/par) | Preço - Custo variável |
| % Margem bruta | Margem bruta ÷ Receita |
| Lucro por par (R$/par) | Lucro total ÷ Volume |
| Break-even (pares/mês) | Custo fixo ÷ Margem unitária |
| Break-even (R$/mês) | Break-even pares × Preço |
| Ponto de equilíbrio (pares/dia) | Break-even pares ÷ 22 dias |

---

## 🎯 Cenários Pré-configurados

### Cenário 1: Break-even Automático
- Volume calculado automaticamente para lucro = 0
- Útil para identificar o ponto de equilíbrio operacional

### Cenário 2: Realista (Meta Inicial)
- Volume: **220 pares/mês** (editável)
- Representa uma meta conservadora de início de operação

### Cenário 3: Otimista (Boa Lucratividade)
- Volume: **350 pares/mês** (editável)
- Representa um cenário de operação consolidada

---

## 📊 Visualizações e Gráficos

### Cards de KPI
- Custo fixo total
- Margem unitária (R$/par) e % margem bruta
- Margem de contribuição total
- Break-even (pares/mês e R$/mês)
- Lucro líquido estimado (mês)
- Lucro por par (R$/par) e ponto de equilíbrio diário (pares/dia)

### Gráficos Interativos
1. **Lucro x Volume**: Curva de lucro com linha de break-even
2. **Estrutura de Custos Fixos**: Gráfico de pizza mostrando distribuição
3. **Waterfall (Receita → Lucro)**: Demonstração visual do resultado
4. **Sensibilidade (Preço vs Volume)**: Heatmap de cenários
5. **Alavancagem Operacional**: Lucro por incremento de 50 pares

---

## 💻 Como Usar

### Opção 1: Planilha Excel

1. **Abra o arquivo**: `Empacadora_Dashboard.xlsx`
2. **Aba "Inputs"**: Edite os valores em amarelo
   - Todos os campos aceitam valores numéricos
   - Validação automática impede valores negativos
3. **Aba "Cálculos"**: Visualize os cálculos intermediários (apenas leitura)
4. **Aba "Dashboard"**: Veja os KPIs e cenários atualizados automaticamente

**Dicas:**
- Use a aba "Inputs" para simular diferentes cenários
- Os gráficos na aba "Dashboard" atualizam automaticamente
- Mantenha cópias para comparar diferentes simulações

### Opção 2: Aplicação Web Streamlit (Interativa)

#### Instalação

```bash
# Instalar dependências
pip install streamlit pandas plotly numpy openpyxl

# Ou usar o requirements.txt
pip install -r requirements.txt
```

#### Execução

```bash
# Executar a aplicação
streamlit run app_dashboard.py

# A aplicação abrirá em http://localhost:8501
```

#### Uso

1. **Sidebar esquerdo**: Ajuste todos os inputs em tempo real
2. **Área principal**: Visualize KPIs, cenários e gráficos atualizados
3. **Gráficos interativos**: Passe o mouse para ver detalhes
4. **Análise de sensibilidade**: Veja como preço e volume impactam o lucro

**Vantagens da versão Streamlit:**
- Simulações em tempo real
- Gráficos interativos e responsivos
- Interface limpa e profissional
- Fácil compartilhamento via URL

---

## 🔍 Assunções Importantes

1. **Modelo de Pessoal**: 1 funcionário em regime CLT com encargos de 70% (INSS + FGTS + provisão 13º)
2. **Imóvel**: Aluguel de 50 m² em Belo Horizonte (padrão de mercado local)
3. **Operação**: 22 dias úteis/mês para cálculo de break-even diário
4. **Impostos**: Campos opcionais (padrão 0% - adicionar conforme legislação)
5. **Formatação**: Todos os valores em reais (R$) com separadores brasileiros
6. **Validações**: Inputs não permitem valores negativos
7. **Margem Unitária**: Diferença entre preço e custo variável (R$ 49,00 com defaults)

---

## ⚠️ Observações Críticas

### Break-even Esperado
Com os valores padrão:
- **Custo fixo total**: ~R$ 6.680,00/mês
- **Margem unitária**: R$ 49,00/par
- **Break-even**: ~137 pares/mês (~6 pares/dia útil)

### Sensibilidade
O modelo é altamente sensível a:
- **Preço**: Redução de 10% no preço reduz margem em ~20%
- **Volume**: Cada 50 pares adicionais geram R$ 2.450 de lucro incremental
- **Custos fixos**: Aumento de 10% no aluguel reduz lucro em ~3%

### Validação de Dados
Todos os cálculos foram validados para:
- Consistência matemática
- Formatação brasileira (R$ e separadores)
- Tratamento de divisões por zero
- Valores negativos em cenários de prejuízo

---

## 📝 Edição e Customização

### Modificar Valores Padrão (Excel)

1. Abra `Empacadora_Dashboard.xlsx`
2. Vá para aba "Inputs"
3. Edite os valores em **amarelo**
4. Os cálculos atualizarão automaticamente

### Modificar Valores Padrão (Streamlit)

1. Abra `app_dashboard.py` em um editor de texto
2. Procure por `value=` nos campos de input
3. Altere os valores padrão
4. Salve e reinicie a aplicação

### Adicionar Novos Custos

**Excel:**
1. Adicione uma linha na seção apropriada em "Inputs"
2. Atualize as fórmulas de soma em "Cálculos"

**Streamlit:**
1. Adicione um novo `st.number_input()` na seção apropriada
2. Inclua na fórmula de soma do custo fixo total

---

## 🚀 Próximos Passos

### Sugestões de Expansão

1. **Análise de Fluxo de Caixa**: Incluir projeção mensal de 12 meses
2. **Análise de Investimento**: Incluir CAPEX inicial e payback
3. **Múltiplos Cenários**: Salvar e comparar simulações
4. **Exportação**: Gerar relatórios em PDF
5. **Integração de Dados**: Conectar a bases de dados reais

---

## 📞 Suporte e Dúvidas

### Validação de Dados
- Todos os valores foram validados com defaults
- Custo fixo total esperado: ~R$ 6.680,00
- Break-even esperado: ~137 pares/mês

### Troubleshooting

**Problema**: Valores não atualizam na planilha
- **Solução**: Pressione F9 para recalcular ou salve e reabra

**Problema**: Streamlit não inicia
- **Solução**: Verifique se todas as dependências estão instaladas com `pip install -r requirements.txt`

**Problema**: Gráficos não aparecem
- **Solução**: Atualize o Plotly com `pip install --upgrade plotly`

---

## 📄 Estrutura de Arquivos

```
empacadora_dashboard/
├── Empacadora_Dashboard.xlsx    # Planilha Excel com dashboard
├── app_dashboard.py              # Aplicação Streamlit
├── gerar_dashboard.py            # Script de geração da planilha
├── requirements.txt              # Dependências Python
└── README.md                     # Este arquivo
```

---

## 📊 Exemplo de Resultado com Defaults

| Métrica | Valor |
|---------|-------|
| Receita (220 pares) | R$ 18.700,00 |
| Custo Variável | R$ 7.920,00 |
| Margem Bruta | R$ 10.780,00 |
| Custo Fixo | R$ 6.680,00 |
| **Lucro Esperado** | **R$ 4.100,00** |
| Margem % | 57,6% |
| Break-even | 137 pares/mês |
| Lucro por Par | R$ 18,64 |

---

## ✅ Checklist de Validação

- [x] Cálculos matemáticos validados
- [x] Formatação brasileira (R$ e separadores)
- [x] Inputs com validação (sem valores negativos)
- [x] Tooltips explicativos
- [x] Painel de assunções e observações
- [x] Material pronto para uso (visual premium, layout limpo)
- [x] Números consistentes em todas as abas
- [x] Gráficos interativos e informativos
- [x] Documentação completa

---

**Dashboard Executivo - Empacadora MG**  
_Desenvolvido para análise de viabilidade financeira_  
_Todos os valores em R$ | Atualizado em tempo real_

---

**Versão**: 1.0  
**Data**: Janeiro 2026  
**Status**: Pronto para Uso ✓
