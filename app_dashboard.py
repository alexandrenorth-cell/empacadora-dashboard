import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime
import numpy as np

# Configuração da página
st.set_page_config(
    page_title="Empacadora Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS customizado
st.markdown("""
    <style>
    .main {
        background-color: #f8f9fa;
    }
    .metric-card {
        background: white;
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    .header-title {
        color: #1f4e78;
        font-size: 2.5em;
        font-weight: bold;
        margin-bottom: 10px;
    }
    </style>
""", unsafe_allow_html=True)

# Título
st.markdown('<div class="header-title">📊 Dashboard Executivo - Empacadora MG</div>', unsafe_allow_html=True)
st.markdown(f"_Simulação de Viabilidade Financeira | Atualizado em {datetime.now().strftime('%d/%m/%Y às %H:%M')}_")
st.divider()

# ==================== SIDEBAR - INPUTS ====================
with st.sidebar:
    st.header("⚙️ Configuração de Inputs")
    st.markdown("---")
    
    st.subheader("📈 Dados Base")
    preco = st.number_input(
        "Preço médio (R$/par)",
        min_value=0.0,
        value=85.0,
        step=1.0,
        key="preco",
        help="Preço de venda por par de placas"
    )
    
    custo_var = st.number_input(
        "Custo variável (R$/par)",
        min_value=0.0,
        value=36.0,
        step=1.0,
        key="custo_var",
        help="Custo direto de produção por par"
    )
    
    volume = st.slider(
        "Volume (pares/mês)",
        min_value=0,
        max_value=500,
        value=220,
        step=10,
        key="volume",
        help="Quantidade de pares a produzir por mês"
    )
    
    st.markdown("---")
    st.subheader("🏢 Custos Fixos - Imóvel")
    aluguel = st.number_input(
        "Aluguel (R$/mês)",
        min_value=0.0,
        value=2000.0,
        step=100.0,
        key="aluguel"
    )
    iptu = st.number_input(
        "IPTU proporcional (R$/mês)",
        min_value=0.0,
        value=150.0,
        step=10.0,
        key="iptu"
    )
    condominio = st.number_input(
        "Condomínio (R$/mês)",
        min_value=0.0,
        value=150.0,
        step=10.0,
        key="condominio"
    )
    
    st.markdown("---")
    st.subheader("👤 Custos Fixos - Pessoal")
    salario = st.number_input(
        "Salário base (R$/mês)",
        min_value=0.0,
        value=1800.0,
        step=100.0,
        key="salario"
    )
    encargos_pct = st.slider(
        "Encargos/provisões (%)",
        min_value=0,
        max_value=100,
        value=70,
        step=5,
        key="encargos_pct",
        help="Percentual de encargos sobre o salário"
    ) / 100
    
    st.markdown("---")
    st.subheader("⚡ Custos Fixos - Operacionais")
    energia = st.number_input(
        "Energia (R$/mês)",
        min_value=0.0,
        value=350.0,
        step=10.0,
        key="energia"
    )
    agua = st.number_input(
        "Água (R$/mês)",
        min_value=0.0,
        value=120.0,
        step=10.0,
        key="agua"
    )
    internet = st.number_input(
        "Internet (R$/mês)",
        min_value=0.0,
        value=120.0,
        step=10.0,
        key="internet"
    )
    telefone = st.number_input(
        "Telefonia/WhatsApp (R$/mês)",
        min_value=0.0,
        value=80.0,
        step=10.0,
        key="telefone"
    )
    
    st.markdown("---")
    st.subheader("📋 Custos Fixos - Administrativos")
    contabilidade = st.number_input(
        "Contabilidade (R$/mês)",
        min_value=0.0,
        value=350.0,
        step=50.0,
        key="contabilidade"
    )
    software = st.number_input(
        "Sistema/software/emissões (R$/mês)",
        min_value=0.0,
        value=150.0,
        step=10.0,
        key="software"
    )
    materiais = st.number_input(
        "Material escritório/limpeza (R$/mês)",
        min_value=0.0,
        value=150.0,
        step=10.0,
        key="materiais"
    )
    outros_fixos = st.number_input(
        "Outros fixos (R$/mês)",
        min_value=0.0,
        value=0.0,
        step=50.0,
        key="outros_fixos"
    )
    
    st.markdown("---")
    st.subheader("💳 Impostos e Taxas (Opcional)")
    col1, col2 = st.columns(2)
    with col1:
        imposto_on = st.checkbox("Imposto sobre faturamento", value=False, key="imposto_on")
    with col2:
        if imposto_on:
            imposto_pct = st.number_input(
                "Imposto (%)",
                min_value=0.0,
                max_value=100.0,
                value=0.0,
                step=0.5,
                key="imposto_pct"
            ) / 100
        else:
            imposto_pct = 0.0
    
    col1, col2 = st.columns(2)
    with col1:
        taxa_cartao_on = st.checkbox("Taxa de cartão", value=False, key="taxa_cartao_on")
    with col2:
        if taxa_cartao_on:
            taxa_cartao_pct = st.number_input(
                "Taxa cartão (%)",
                min_value=0.0,
                max_value=100.0,
                value=0.0,
                step=0.5,
                key="taxa_cartao_pct"
            ) / 100
        else:
            taxa_cartao_pct = 0.0

# ==================== CÁLCULOS ====================
# Custos fixos
custo_imovel = aluguel + iptu + condominio
custo_pessoal = salario * (1 + encargos_pct)
custo_operacional = energia + agua + internet + telefone
custo_administrativo = contabilidade + software + materiais
custo_fixo_total = custo_imovel + custo_pessoal + custo_operacional + custo_administrativo + outros_fixos

# Demonstração de resultado
receita = volume * preco
custo_var_total = volume * custo_var
margem_bruta = receita - custo_var_total
imposto = receita * imposto_pct
taxa_cartao = receita * taxa_cartao_pct
margem_contribuicao = margem_bruta - imposto - taxa_cartao
lucro = margem_contribuicao - custo_fixo_total

# Indicadores operacionais
margem_unitaria = preco - custo_var
pct_margem_bruta = (margem_bruta / receita * 100) if receita > 0 else 0
lucro_por_par = (lucro / volume) if volume > 0 else 0
break_even_pares = (custo_fixo_total / margem_unitaria) if margem_unitaria > 0 else 0
break_even_reais = break_even_pares * preco
eq_diario = break_even_pares / 22

# ==================== MAIN CONTENT ====================
# Seção de KPIs
st.subheader("📊 Indicadores-Chave (KPIs)")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Custo Fixo Total",
        f"R$ {custo_fixo_total:,.2f}".replace(",", "."),
        delta=None
    )

with col2:
    st.metric(
        "Margem Unitária",
        f"R$ {margem_unitaria:,.2f}".replace(",", "."),
        delta=f"{(margem_unitaria/preco*100):.1f}%" if preco > 0 else "0%"
    )

with col3:
    st.metric(
        "Margem Bruta %",
        f"{pct_margem_bruta:.1f}%",
        delta=None
    )

with col4:
    st.metric(
        "Break-even",
        f"{int(break_even_pares)} pares",
        delta=f"R$ {break_even_reais:,.0f}".replace(",", ".")
    )

col5, col6, col7, col8 = st.columns(4)

with col5:
    lucro_status = "✓ Positivo" if lucro > 0 else "✗ Negativo" if lucro < 0 else "Neutro"
    st.metric(
        "Lucro/Prejuízo",
        f"R$ {lucro:,.2f}".replace(",", "."),
        delta=lucro_status
    )

with col6:
    st.metric(
        "Lucro por Par",
        f"R$ {lucro_por_par:,.2f}".replace(",", "."),
        delta=None
    )

with col7:
    st.metric(
        "Eq. Diário",
        f"{eq_diario:.1f} pares",
        delta="(22 dias úteis)"
    )

with col8:
    margem_contrib_pct = (margem_contribuicao / receita * 100) if receita > 0 else 0
    st.metric(
        "Margem Contribuição",
        f"{margem_contrib_pct:.1f}%",
        delta=f"R$ {margem_contribuicao:,.0f}".replace(",", ".")
    )

st.divider()

# Seção de Cenários
st.subheader("🎯 Análise de Cenários")

# Calcular cenários
cenarios = []

# Cenário 1: Break-even
vol_be = int(break_even_pares)
rec_be = vol_be * preco
cv_be = vol_be * custo_var
mg_be = rec_be - cv_be
lucro_be = mg_be - custo_fixo_total
pct_be = (mg_be / rec_be * 100) if rec_be > 0 else 0

cenarios.append({
    "Cenário": "Break-even",
    "Volume (pares)": vol_be,
    "Receita": rec_be,
    "Custo Variável": cv_be,
    "Margem Bruta": mg_be,
    "Custo Fixo": custo_fixo_total,
    "Lucro/Prejuízo": lucro_be,
    "Margem %": pct_be
})

# Cenário 2: Realista
vol_real = 220
rec_real = vol_real * preco
cv_real = vol_real * custo_var
mg_real = rec_real - cv_real
lucro_real = mg_real - custo_fixo_total
pct_real = (mg_real / rec_real * 100) if rec_real > 0 else 0

cenarios.append({
    "Cenário": "Realista",
    "Volume (pares)": vol_real,
    "Receita": rec_real,
    "Custo Variável": cv_real,
    "Margem Bruta": mg_real,
    "Custo Fixo": custo_fixo_total,
    "Lucro/Prejuízo": lucro_real,
    "Margem %": pct_real
})

# Cenário 3: Otimista
vol_otim = 350
rec_otim = vol_otim * preco
cv_otim = vol_otim * custo_var
mg_otim = rec_otim - cv_otim
lucro_otim = mg_otim - custo_fixo_total
pct_otim = (mg_otim / rec_otim * 100) if rec_otim > 0 else 0

cenarios.append({
    "Cenário": "Otimista",
    "Volume (pares)": vol_otim,
    "Receita": rec_otim,
    "Custo Variável": cv_otim,
    "Margem Bruta": mg_otim,
    "Custo Fixo": custo_fixo_total,
    "Lucro/Prejuízo": lucro_otim,
    "Margem %": pct_otim
})

df_cenarios = pd.DataFrame(cenarios)

# Formatar para exibição
df_display = df_cenarios.copy()
for col in ["Receita", "Custo Variável", "Margem Bruta", "Custo Fixo", "Lucro/Prejuízo"]:
    df_display[col] = df_display[col].apply(lambda x: f"R$ {x:,.2f}".replace(",", "."))
df_display["Margem %"] = df_display["Margem %"].apply(lambda x: f"{x:.1f}%")

st.dataframe(df_display, use_container_width=True, hide_index=True)

st.divider()

# Gráficos
col1, col2 = st.columns(2)

with col1:
    # Gráfico: Lucro x Volume
    volumes = np.arange(0, 501, 10)
    lucros = []
    for v in volumes:
        rec = v * preco
        cv = v * custo_var
        mg = rec - cv
        imp = rec * imposto_pct
        taxa = rec * taxa_cartao_pct
        luc = mg - imp - taxa - custo_fixo_total
        lucros.append(luc)
    
    fig_lucro = go.Figure()
    fig_lucro.add_trace(go.Scatter(
        x=volumes,
        y=lucros,
        mode='lines',
        name='Lucro/Prejuízo',
        line=dict(color='#1f4e78', width=3),
        fill='tozeroy'
    ))
    fig_lucro.add_hline(y=0, line_dash="dash", line_color="red", annotation_text="Break-even")
    fig_lucro.add_vline(x=break_even_pares, line_dash="dash", line_color="green", annotation_text="BE")
    
    fig_lucro.update_layout(
        title="Lucro x Volume",
        xaxis_title="Volume (pares/mês)",
        yaxis_title="Lucro/Prejuízo (R$)",
        hovermode='x unified',
        template='plotly_white',
        height=400
    )
    st.plotly_chart(fig_lucro, use_container_width=True)

with col2:
    # Gráfico: Estrutura de Custos Fixos
    custos_labels = ["Imóvel", "Pessoal", "Operacionais", "Administrativos", "Outros"]
    custos_valores = [custo_imovel, custo_pessoal, custo_operacional, custo_administrativo, outros_fixos]
    
    fig_pizza = go.Figure(data=[go.Pie(
        labels=custos_labels,
        values=custos_valores,
        hovertemplate='<b>%{label}</b><br>R$ %{value:,.2f}<br>%{percent}<extra></extra>'
    )])
    fig_pizza.update_layout(
        title="Estrutura de Custos Fixos",
        height=400
    )
    st.plotly_chart(fig_pizza, use_container_width=True)

col3, col4 = st.columns(2)

with col3:
    # Gráfico: Waterfall
    fig_waterfall = go.Figure(go.Waterfall(
        x=["Receita", "Custo Variável", "Impostos", "Taxa Cartão", "Custo Fixo", "Lucro"],
        y=[receita, -custo_var_total, -imposto, -taxa_cartao, -custo_fixo_total, lucro],
        connector={"line": {"color": "rgba(63, 63, 63, 0.5)"}},
        decreasing={"marker": {"color": "Crimson"}},
        increasing={"marker": {"color": "Green"}},
        totals={"marker": {"color": "blue"}}
    ))
    fig_waterfall.update_layout(
        title="Demonstração de Resultado (Waterfall)",
        yaxis_title="Valor (R$)",
        height=400,
        template='plotly_white'
    )
    st.plotly_chart(fig_waterfall, use_container_width=True)

with col4:
    # Gráfico: Sensibilidade Preço vs Volume
    precos_sens = np.arange(preco * 0.8, preco * 1.2, preco * 0.05)
    volumes_sens = np.arange(break_even_pares * 0.5, break_even_pares * 2.5, break_even_pares * 0.2)
    
    lucros_sens = np.zeros((len(precos_sens), len(volumes_sens)))
    
    for i, p in enumerate(precos_sens):
        for j, v in enumerate(volumes_sens):
            rec = v * p
            cv = v * custo_var
            mg = rec - cv
            imp = rec * imposto_pct
            taxa = rec * taxa_cartao_pct
            lucros_sens[i, j] = mg - imp - taxa - custo_fixo_total
    
    fig_sens = go.Figure(data=go.Heatmap(
        z=lucros_sens,
        x=[f"{int(v)}" for v in volumes_sens],
        y=[f"R$ {p:.0f}" for p in precos_sens],
        colorscale='RdYlGn',
        zmid=0
    ))
    fig_sens.update_layout(
        title="Sensibilidade: Preço vs Volume",
        xaxis_title="Volume (pares/mês)",
        yaxis_title="Preço (R$/par)",
        height=400
    )
    st.plotly_chart(fig_sens, use_container_width=True)

st.divider()

# Seção: Estrutura de Custos Fixos
st.subheader("💰 Detalhamento de Custos Fixos")

col1, col2 = st.columns(2)

with col1:
    st.write("**Imóvel**")
    st.write(f"  • Aluguel: R$ {aluguel:,.2f}")
    st.write(f"  • IPTU: R$ {iptu:,.2f}")
    st.write(f"  • Condomínio: R$ {condominio:,.2f}")
    st.write(f"  **Subtotal: R$ {custo_imovel:,.2f}**")
    
    st.write("**Pessoal**")
    st.write(f"  • Salário: R$ {salario:,.2f}")
    st.write(f"  • Encargos ({encargos_pct*100:.0f}%): R$ {salario * encargos_pct:,.2f}")
    st.write(f"  **Subtotal: R$ {custo_pessoal:,.2f}**")

with col2:
    st.write("**Operacionais**")
    st.write(f"  • Energia: R$ {energia:,.2f}")
    st.write(f"  • Água: R$ {agua:,.2f}")
    st.write(f"  • Internet: R$ {internet:,.2f}")
    st.write(f"  • Telefone: R$ {telefone:,.2f}")
    st.write(f"  **Subtotal: R$ {custo_operacional:,.2f}**")
    
    st.write("**Administrativos**")
    st.write(f"  • Contabilidade: R$ {contabilidade:,.2f}")
    st.write(f"  • Software: R$ {software:,.2f}")
    st.write(f"  • Materiais: R$ {materiais:,.2f}")
    st.write(f"  **Subtotal: R$ {custo_administrativo:,.2f}**")

st.divider()

# Seção: Assunções
st.subheader("📝 Assunções e Observações")

assuncoes_text = f"""
- **Modelo Base**: 1 funcionário em regime CLT com encargos de {encargos_pct*100:.0f}% (padrão INSS + FGTS + provisão 13º)
- **Imóvel**: Aluguel de 50 m² em Belo Horizonte (padrão de mercado local)
- **Operação**: 22 dias úteis/mês para cálculo de break-even diário
- **Impostos e Taxas**: Campos opcionais (padrão 0% - adicionar conforme necessário)
- **Formatação**: Todos os valores em reais (R$) com separadores brasileiros
- **Validações**: Inputs não permitem valores negativos
- **Alavancagem Operacional**: Cada 50 pares adicionais geram R$ {(margem_unitaria * 50):,.2f} de lucro incremental
- **Margem Unitária**: R$ {margem_unitaria:,.2f} por par (diferença entre preço e custo variável)
"""

st.info(assuncoes_text)

st.divider()

# Footer
st.markdown("""
---
**Dashboard Executivo - Empacadora MG**  
Desenvolvido para análise de viabilidade financeira  
_Todos os valores em R$ | Atualizado em tempo real_
""")
