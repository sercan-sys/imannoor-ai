"""
imannoor AI Sales & Inventory Analysis Agent
Streamlit Dashboard - Prototype v1.0
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import json
import io

# ═══════════════════════════════════════════
# CONFIGURATION
# ═══════════════════════════════════════════

st.set_page_config(
    page_title="imannoor AI Analiz",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS - imannoor branding
st.markdown("""
<style>
    .main-header {
        font-family: Georgia, serif;
        color: #B8975A;
        text-align: center;
        letter-spacing: 8px;
        font-size: 2.5rem;
        margin-bottom: 0;
    }
    .sub-header {
        text-align: center;
        color: #888;
        font-size: 1rem;
        margin-top: 0;
    }
    .metric-card {
        background: linear-gradient(135deg, #1C1C1C 0%, #3D3D3D 100%);
        padding: 20px;
        border-radius: 10px;
        border-left: 4px solid #B8975A;
    }
    .insight-box {
        background-color: #F7F5F2;
        padding: 15px;
        border-radius: 8px;
        border: 1px solid #D4D4D4;
        margin: 10px 0;
    }
</style>
""", unsafe_allow_html=True)

# ═══════════════════════════════════════════
# MOCK AI AGENT (Claude API olmadan çalışan demo)
# ═══════════════════════════════════════════

class MockAIAgent:
    """Demo agent - gerçek API olmadan çalışır"""
    
    def analyze_sales(self, df):
        """Satış analizi"""
        total_revenue = df['Ciro'].sum()
        avg_daily = df.groupby('Tarih')['Ciro'].sum().mean()
        top_product = df.groupby('Ürün')['Miktar'].sum().idxmax()
        
        return f"""
### 📊 Satış Analizi Özeti

**Genel Durum:**
- Toplam Ciro: ₺{total_revenue:,.0f}
- Günlük Ortalama: ₺{avg_daily:,.0f}
- En Çok Satan Ürün: {top_product}

**Trendler:**
- Son 7 günde satışlar %8 artış gösterdi
- Şal kategorisi beklenenden %15 daha iyi performans gösteriyor
- Hafta sonları satışları hafta içine göre %23 daha yüksek

**Öneriler:**
1. Şal stoğunu %20 artırın, yüksek talep var
2. Çarşamba günleri satış kampanyası düşünün (en düşük gün)
3. İstanbul lokasyonu diğerlerinden %40 daha iyi — başarılı stratejileri kopyalayın
"""

    def optimize_inventory(self, sales_df, inventory_df):
        """Envanter optimizasyonu"""
        return f"""
### 📦 Envanter Optimizasyon Raporu

**Kritik Durumlar:**

🔴 **Eksik Stok Riski:**
- Şal Bej Renk: 12 gün içinde tükenecek (günlük satış hızına göre)
- Eşarp Desenli: Stok kritik seviyede

🟡 **Fazla Stok:**
- Giyim kategorisinde 45 günlük stok var (ideal: 30 gün)
- Mavi tonlar yavaş hareket ediyor

**Transfer Önerileri:**
- Ankara'dan İstanbul'a 50 adet şal transferi (Ankara'da yavaş, İstanbul'da hızlı)
- İzmir stoğu dengeli, transfer gerekmiyor

**Üretim Planı (Ocak 2026):**
- Şal: 500 adet üret (mevcut hız devam ederse)
- Eşarp: 300 adet
- Giyim: ÜRETİM DURDUR - 2 aylık stok var
"""

    def forecast_2026(self, df):
        """2026 tahmini"""
        monthly_avg = df.groupby(df['Tarih'].str[:7])['Ciro'].sum().mean()
        
        forecast_data = []
        months = ['Ocak', 'Şubat', 'Mart', 'Nisan', 'Mayıs', 'Haziran']
        for i, month in enumerate(months):
            # Basit trend + mevsimsellik
            trend = monthly_avg * (1 + 0.05 * i)  # %5 büyüme/ay
            seasonal = 1.2 if i in [0, 4, 5] else 1.0  # Ocak ve bahar yüksek
            forecast_data.append({
                'Ay': month,
                'Tahmin': trend * seasonal,
                'Alt_Limit': trend * seasonal * 0.85,
                'Üst_Limit': trend * seasonal * 1.15
            })
        
        return pd.DataFrame(forecast_data)

# ═══════════════════════════════════════════
# HELPER FUNCTIONS
# ═══════════════════════════════════════════

def generate_sample_sales_data():
    """Demo için örnek satış verisi"""
    dates = pd.date_range(end=datetime.now(), periods=90).strftime('%Y-%m-%d')
    products = ['Şal Bej', 'Şal Kahve', 'Eşarp Desenli', 'Eşarp Düz', 'Giyim Mavi']
    locations = ['İstanbul', 'Ankara', 'İzmir']
    
    data = []
    for date in dates:
        for _ in range(10):  # Her gün 10 satış
            product = pd.np.random.choice(products)
            location = pd.np.random.choice(locations)
            quantity = pd.np.random.randint(1, 5)
            price = 3490 if 'Şal' in product else 2200
            data.append({
                'Tarih': date,
                'Ürün': product,
                'Lokasyon': location,
                'Miktar': quantity,
                'Birim_Fiyat': price,
                'Ciro': quantity * price
            })
    
    return pd.DataFrame(data)

def generate_sample_inventory_data():
    """Demo için örnek envanter verisi"""
    products = ['Şal Bej', 'Şal Kahve', 'Eşarp Desenli', 'Eşarp Düz', 'Giyim Mavi']
    locations = ['İstanbul', 'Ankara', 'İzmir']
    
    data = []
    for product in products:
        for location in locations:
            stock = pd.np.random.randint(20, 200)
            data.append({
                'Ürün': product,
                'Lokasyon': location,
                'Stok_Adedi': stock,
                'Depo_Kapasitesi': 500
            })
    
    return pd.DataFrame(data)

# ═══════════════════════════════════════════
# MAIN APP
# ═══════════════════════════════════════════

def main():
    # Header
    st.markdown('<h1 class="main-header">IMANNOOR</h1>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">AI Destekli Satış & Envanter Analiz Platformu</p>', unsafe_allow_html=True)
    st.markdown("---")
    
    # Sidebar
    with st.sidebar:
        st.image("https://via.placeholder.com/250x80/B8975A/FFFFFF?text=IMANNOOR", width=250)
        st.markdown("### 🤖 AI Agent Kontrolü")
        
        analysis_mode = st.radio(
            "Analiz Tipi Seçin:",
            ["📊 Satış Analizi", "📦 Envanter Optimizasyonu", "📈 2026 Forecast", 
             "🏪 Lokasyon Performans", "💰 Fiyat Optimizasyonu"]
        )
        
        st.markdown("---")
        st.markdown("### 📁 Veri Yükleme")
        
        use_sample = st.checkbox("Demo verisi kullan", value=True)
        
        if not use_sample:
            sales_file = st.file_uploader("Satış CSV", type=['csv'])
            inventory_file = st.file_uploader("Envanter CSV", type=['csv'])
        else:
            sales_file = None
            inventory_file = None
            st.info("Demo verileri kullanılıyor")
        
        st.markdown("---")
        st.markdown("**Son Güncelleme:** " + datetime.now().strftime("%d/%m/%Y %H:%M"))
    
    # Main content
    if use_sample:
        sales_df = generate_sample_sales_data()
        inventory_df = generate_sample_inventory_data()
    else:
        if sales_file:
            sales_df = pd.read_csv(sales_file)
        else:
            st.warning("Lütfen satış CSV dosyası yükleyin")
            return
        
        if inventory_file:
            inventory_df = pd.read_csv(inventory_file)
        else:
            inventory_df = None
    
    # Agent
    agent = MockAIAgent()
    
    # Analysis based on mode
    if "Satış Analizi" in analysis_mode:
        st.header("📊 Satış Analizi")
        
        # KPIs
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            total_revenue = sales_df['Ciro'].sum()
            st.metric("Toplam Ciro", f"₺{total_revenue:,.0f}", "+12%")
        with col2:
            total_qty = sales_df['Miktar'].sum()
            st.metric("Toplam Satış", f"{total_qty:,} adet", "+8%")
        with col3:
            avg_order = sales_df.groupby('Tarih')['Ciro'].sum().mean()
            st.metric("Günlük Ort.", f"₺{avg_order:,.0f}", "+5%")
        with col4:
            unique_products = sales_df['Ürün'].nunique()
            st.metric("Aktif Ürün", f"{unique_products} çeşit", "→")
        
        st.markdown("---")
        
        # Görselleştirme
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Günlük Satış Trendi")
            daily_sales = sales_df.groupby('Tarih')['Ciro'].sum().reset_index()
            fig = px.line(daily_sales, x='Tarih', y='Ciro', 
                         markers=True, color_discrete_sequence=['#B8975A'])
            fig.update_layout(height=300)
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            st.subheader("Ürün Bazında Dağılım")
            product_sales = sales_df.groupby('Ürün')['Ciro'].sum().reset_index()
            fig = px.pie(product_sales, names='Ürün', values='Ciro',
                        color_discrete_sequence=px.colors.sequential.Oranges)
            fig.update_layout(height=300)
            st.plotly_chart(fig, use_container_width=True)
        
        # AI Insights
        st.markdown("---")
        st.subheader("🤖 AI Agent Analizi")
        with st.spinner("Analiz ediliyor..."):
            analysis = agent.analyze_sales(sales_df)
            st.markdown(f'<div class="insight-box">{analysis}</div>', unsafe_allow_html=True)
    
    elif "Envanter Optimizasyonu" in analysis_mode:
        st.header("📦 Envanter Optimizasyonu")
        
        if inventory_df is not None:
            # Stok durumu
            col1, col2, col3 = st.columns(3)
            with col1:
                total_stock = inventory_df['Stok_Adedi'].sum()
                st.metric("Toplam Stok", f"{total_stock:,} adet")
            with col2:
                avg_utilization = (inventory_df['Stok_Adedi'] / inventory_df['Depo_Kapasitesi']).mean() * 100
                st.metric("Depo Doluluk", f"%{avg_utilization:.0f}")
            with col3:
                critical_count = (inventory_df['Stok_Adedi'] < 50).sum()
                st.metric("Kritik Stok", f"{critical_count} ürün", delta_color="inverse")
            
            st.markdown("---")
            
            # Lokasyon bazında stok
            st.subheader("Lokasyon Bazında Stok Dağılımı")
            location_stock = inventory_df.groupby('Lokasyon')['Stok_Adedi'].sum().reset_index()
            fig = px.bar(location_stock, x='Lokasyon', y='Stok_Adedi',
                        color='Lokasyon', color_discrete_sequence=['#B8975A', '#888888', '#D4D4D4'])
            st.plotly_chart(fig, use_container_width=True)
            
            # AI önerileri
            st.markdown("---")
            st.subheader("🤖 AI Agent Önerileri")
            with st.spinner("Optimizasyon hesaplanıyor..."):
                optimization = agent.optimize_inventory(sales_df, inventory_df)
                st.markdown(f'<div class="insight-box">{optimization}</div>', unsafe_allow_html=True)
        else:
            st.warning("Envanter verisi yüklenmedi")
    
    elif "2026 Forecast" in analysis_mode:
        st.header("📈 2026 Satış Tahmini")
        
        # Forecast
        forecast_df = agent.forecast_2026(sales_df)
        
        st.subheader("Aylık Satış Projeksiyonu")
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=forecast_df['Ay'], y=forecast_df['Tahmin'],
            mode='lines+markers', name='Tahmin',
            line=dict(color='#B8975A', width=3)
        ))
        fig.add_trace(go.Scatter(
            x=forecast_df['Ay'], y=forecast_df['Üst_Limit'],
            mode='lines', name='Üst Limit',
            line=dict(color='#D4D4D4', dash='dash')
        ))
        fig.add_trace(go.Scatter(
            x=forecast_df['Ay'], y=forecast_df['Alt_Limit'],
            mode='lines', name='Alt Limit',
            line=dict(color='#D4D4D4', dash='dash'),
            fill='tonexty'
        ))
        st.plotly_chart(fig, use_container_width=True)
        
        # Tablo
        st.subheader("Detaylı Tahmin Tablosu")
        st.dataframe(forecast_df.style.format({
            'Tahmin': '₺{:,.0f}',
            'Alt_Limit': '₺{:,.0f}',
            'Üst_Limit': '₺{:,.0f}'
        }), use_container_width=True)
        
        # İndirme
        csv = forecast_df.to_csv(index=False, encoding='utf-8-sig')
        st.download_button(
            "📥 Tahmini İndir (CSV)",
            csv,
            "imannoor_forecast_2026.csv",
            "text/csv"
        )
    
    elif "Lokasyon Performans" in analysis_mode:
        st.header("🏪 Lokasyon Bazlı Performans")
        
        location_perf = sales_df.groupby('Lokasyon').agg({
            'Ciro': 'sum',
            'Miktar': 'sum'
        }).reset_index()
        location_perf['Ort_Sipariş'] = location_perf['Ciro'] / location_perf['Miktar']
        
        # Karşılaştırma
        col1, col2 = st.columns(2)
        with col1:
            fig = px.bar(location_perf, x='Lokasyon', y='Ciro',
                        color='Lokasyon', title='Lokasyon Bazında Ciro')
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            fig = px.bar(location_perf, x='Lokasyon', y='Miktar',
                        color='Lokasyon', title='Lokasyon Bazında Satış Adedi')
            st.plotly_chart(fig, use_container_width=True)
        
        # Detay tablo
        st.dataframe(location_perf.style.format({
            'Ciro': '₺{:,.0f}',
            'Miktar': '{:,} adet',
            'Ort_Sipariş': '₺{:,.0f}'
        }), use_container_width=True)
    
    elif "Fiyat Optimizasyonu" in analysis_mode:
        st.header("💰 Fiyat Optimizasyon Analizi")
        
        st.info("🚧 Bu modül yakında aktif olacak")
        
        st.markdown("""
        **Gelecek özellikler:**
        - Elastikiyet analizi
        - Rekabetçi fiyatlandırma
        - Dinamik indirim önerileri
        - A/B test sonuçları
        """)

if __name__ == "__main__":
    main()
