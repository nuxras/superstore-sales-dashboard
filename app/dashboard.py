import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import os

st.set_page_config(page_title="Superstore Sales Dashboard", layout="wide", page_icon="📈")

@st.cache_data
def load_data():
    df = pd.read_csv('data/Sample - Superstore.csv', encoding='windows-1252')
    df['Order Date'] = pd.to_datetime(df['Order Date'])
    df['Ship Date'] = pd.to_datetime(df['Ship Date'])
    df['Year'] = df['Order Date'].dt.year
    df['Month'] = df['Order Date'].dt.month
    df['Quarter'] = df['Order Date'].dt.quarter
    df['Year-Month'] = df['Order Date'].dt.to_period('M').astype(str)
    return df

df = load_data()

# --- Sidebar Filters ---
st.sidebar.title("Filters")
years = st.sidebar.multiselect("Select Year", options=sorted(df['Year'].unique()), default=sorted(df['Year'].unique()))
categories = st.sidebar.multiselect("Select Category", options=df['Category'].unique(), default=df['Category'].unique())
regions = st.sidebar.multiselect("Select Region", options=df['Region'].unique(), default=df['Region'].unique())

# Apply filters
filtered_df = df[(df['Year'].isin(years)) & (df['Category'].isin(categories)) & (df['Region'].isin(regions))]

if filtered_df.empty:
    st.warning("No data available for the selected filters.")
    st.stop()

# --- KPI Cards ---
st.title("📊 Superstore Sales & Revenue Dashboard")
st.markdown("Explore trends, product performance, and category breakdowns.")

total_revenue = filtered_df['Sales'].sum()
total_profit = filtered_df['Profit'].sum()
profit_margin = (total_profit / total_revenue) * 100 if total_revenue > 0 else 0
total_orders = filtered_df['Order ID'].nunique()

kpi1, kpi2, kpi3, kpi4 = st.columns(4)
kpi1.metric("Total Revenue", f"${total_revenue:,.2f}")
kpi2.metric("Total Profit", f"${total_profit:,.2f}")
kpi3.metric("Profit Margin", f"{profit_margin:.2f}%")
kpi4.metric("Total Orders", f"{total_orders:,}")

st.markdown("---")

# --- Tabs ---
tab1, tab2, tab3, tab4 = st.tabs(["📈 Revenue & Profit Trend", "🛒 Product Analysis", "📂 Category Breakdown", "💡 Insights Summary"])

with tab1:
    st.header("Revenue & Profit Trends")
    col1, col2 = st.columns(2)
    
    # Line chart revenue bulanan
    monthly_rev = filtered_df.groupby('Year-Month')['Sales'].sum().reset_index()
    fig_rev = px.line(monthly_rev, x='Year-Month', y='Sales', title='Monthly Revenue Trend', markers=True, color_discrete_sequence=['#1f77b4'])
    col1.plotly_chart(fig_rev, use_container_width=True)
    
    # Line chart profit bulanan
    monthly_prof = filtered_df.groupby('Year-Month')['Profit'].sum().reset_index()
    fig_prof = px.line(monthly_prof, x='Year-Month', y='Profit', title='Monthly Profit Trend', markers=True, color_discrete_sequence=['#2ca02c'])
    col2.plotly_chart(fig_prof, use_container_width=True)
    
    col3, col4 = st.columns(2)
    
    # Bar chart revenue per quarter
    quarterly_rev = filtered_df.groupby(['Year', 'Quarter'])['Sales'].sum().reset_index()
    quarterly_rev['Period'] = quarterly_rev['Year'].astype(str) + '-Q' + quarterly_rev['Quarter'].astype(str)
    fig_q_rev = px.bar(quarterly_rev, x='Period', y='Sales', title='Quarterly Revenue Performance', color='Sales', color_continuous_scale='Blues')
    col3.plotly_chart(fig_q_rev, use_container_width=True)
    
    # YoY Growth Comparison
    yearly_rev = filtered_df.groupby('Year')['Sales'].sum().reset_index()
    yearly_rev['YoY Growth %'] = yearly_rev['Sales'].pct_change() * 100
    fig_yoy = go.Figure()
    fig_yoy.add_trace(go.Bar(x=yearly_rev['Year'].astype(str), y=yearly_rev['Sales'], name='Revenue', marker_color='lightblue'))
    fig_yoy.add_trace(go.Scatter(x=yearly_rev['Year'].astype(str), y=yearly_rev['YoY Growth %'], name='YoY Growth %', yaxis='y2', mode='lines+markers', line=dict(color='orange', width=3)))
    fig_yoy.update_layout(title='Year-over-Year Revenue Growth', yaxis=dict(title='Revenue ($)'), yaxis2=dict(title='YoY Growth (%)', overlaying='y', side='right'))
    col4.plotly_chart(fig_yoy, use_container_width=True)

with tab2:
    st.header("Product Analysis")
    col1, col2 = st.columns(2)
    
    # Top 10 by Revenue
    top_rev_prod = filtered_df.groupby('Product Name')['Sales'].sum().nlargest(10).reset_index()
    fig_top_rev = px.bar(top_rev_prod, y='Product Name', x='Sales', orientation='h', title='Top 10 Products by Revenue', color='Sales', color_continuous_scale='Viridis')
    fig_top_rev.update_layout(yaxis={'categoryorder':'total ascending'})
    col1.plotly_chart(fig_top_rev, use_container_width=True)
    
    # Top 10 by Profit
    top_prof_prod = filtered_df.groupby('Product Name')['Profit'].sum().nlargest(10).reset_index()
    fig_top_prof = px.bar(top_prof_prod, y='Product Name', x='Profit', orientation='h', title='Top 10 Products by Profit', color='Profit', color_continuous_scale='Greens')
    fig_top_prof.update_layout(yaxis={'categoryorder':'total ascending'})
    col2.plotly_chart(fig_top_prof, use_container_width=True)
    
    # Negative Profit Table
    st.subheader("Products with Negative Profit (Loss Leaders)")
    loss_leaders = filtered_df.groupby('Product Name').agg({'Sales':'sum', 'Profit':'sum'}).reset_index()
    loss_leaders = loss_leaders[loss_leaders['Profit'] < 0].sort_values('Profit', ascending=True).head(15)
    st.dataframe(loss_leaders.style.format({'Sales': '${:,.2f}', 'Profit': '${:,.2f}'}), use_container_width=True)

with tab3:
    st.header("Category Breakdown")
    col1, col2 = st.columns(2)
    
    # Grouped Bar Category/Sub-category
    cat_sub_rev = filtered_df.groupby(['Category', 'Sub-Category'])['Sales'].sum().reset_index()
    fig_cat = px.bar(cat_sub_rev, x='Sub-Category', y='Sales', color='Category', title='Sales by Category & Sub-Category', barmode='group')
    col1.plotly_chart(fig_cat, use_container_width=True)
    
    # Profit Margin Heatmap
    subcat_prof = filtered_df.groupby(['Category', 'Sub-Category']).agg({'Sales':'sum', 'Profit':'sum'}).reset_index()
    subcat_prof['Profit Margin %'] = (subcat_prof['Profit'] / subcat_prof['Sales']) * 100
    
    heatmap_data = subcat_prof.pivot(index='Category', columns='Sub-Category', values='Profit Margin %')
    fig_heat = px.imshow(heatmap_data, text_auto=".2f", aspect="auto", title='Profit Margin % Heatmap by Sub-Category', color_continuous_scale='RdYlGn')
    col2.plotly_chart(fig_heat, use_container_width=True)

with tab4:
    st.header("💡 Key Business Insights")
    
    st.info("**1. Q4 Seasonality Impact**\\n\\n**Fact**: Q4 (Nov-Dec) generates disproportionately high revenue but often sees dips in profit margin due to aggressive discounting.\\n\\n**Recommendation**: Optimize Q4 discounting strategies by offering tiered promotions to protect profit margins while maintaining high volume.")
    
    st.warning("**2. Loss Leaders Identification**\\n\\n**Fact**: Sub-categories like Tables and Bookcases are operating at an overall negative profit margin.\\n\\n**Recommendation**: Review pricing and supplier costs for these items. Consider bundling low-margin items with high-margin items like office supplies to offset losses.")
    
    st.success("**3. High Margin Opportunities**\\n\\n**Fact**: Labels, Paper, and Envelopes yield the highest profit margins (>40%) despite lower overall revenue.\\n\\n**Recommendation**: Increase marketing and cross-selling efforts for these high-margin items during the checkout process to boost overall profitability.")
    
    st.info("**4. Order Value Distribution**\\n\\n**Fact**: The vast majority of individual transactions are under $100.\\n\\n**Recommendation**: Implement a loyalty program or 'free shipping threshold' just above the median order value to encourage customers to add more items to their cart.")
    
    st.success("**5. Shipping Strategy**\\n\\n**Fact**: Standard Class shipping handles ~60% of volume and maintains stable margins.\\n\\n**Recommendation**: Continue utilizing Standard Class as the default, but consider negotiating better bulk rates with carriers to further widen the margin on this popular method.")
