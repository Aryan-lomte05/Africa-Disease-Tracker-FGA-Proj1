"""
Disease Tracking Dashboard for Africa
Main Streamlit Application
"""

import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime
import config
import utils
from data_fetcher import DiseaseDataFetcher
import visualizations as viz

# Page configuration
st.set_page_config(
    page_title="🌍 Africa Disease Tracker",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Apply custom CSS
st.markdown(utils.create_custom_css(), unsafe_allow_html=True)

# Initialize data fetcher
@st.cache_resource
def get_data_fetcher():
    return DiseaseDataFetcher()

data_fetcher = get_data_fetcher()

# Sidebar
with st.sidebar:
    st.title("🏥 Disease Tracker")
    st.markdown("---")
    
    # Disease selection
    selected_disease = st.selectbox(
        "Select Disease",
        list(config.DISEASE_INDICATORS.keys()),
        help="Choose which disease to analyze"
    )
    
    st.markdown("---")
    
    # Year range selection
    st.subheader("Time Period")
    year_range = st.slider(
        "Select Year Range",
        config.DEFAULT_START_YEAR,
        config.DEFAULT_END_YEAR,
        (config.DEFAULT_START_YEAR, config.DEFAULT_END_YEAR)
    )
    
    selected_year = st.select_slider(
        "Focus Year",
        options=list(range(year_range[0], year_range[1] + 1)),
        value=year_range[1]
    )
    
    st.markdown("---")
    
    # View options
    st.subheader("Display Options")
    show_demographics = st.checkbox("Show Demographics", value=True)
    show_trends = st.checkbox("Show Trends", value=True)
    show_comparative = st.checkbox("Show Comparative Analysis", value=True)
    
    st.markdown("---")
    st.caption("Data Source: WHO Global Health Observatory")
    st.caption(f"Last Updated: {datetime.now().strftime('%Y-%m-%d')}")

# Main content
st.title(f"🌍 {selected_disease} Tracking in Africa")
st.markdown(f"### Comprehensive Analysis and Insights {utils.get_emoji_for_disease(selected_disease)}")

# Load data
@st.cache_data
def load_disease_data(disease, years):
    years_list = list(range(years[0], years[1] + 1))
    return data_fetcher.get_disease_data(disease, years_list)

with st.spinner("Loading disease data..."):
    df = load_disease_data(selected_disease, year_range)
    summary_stats = data_fetcher.get_summary_statistics(df, selected_disease)

# Key Metrics Row
st.markdown("## 📊 Key Statistics")
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        label="Total Cases (Latest Year)",
        value=utils.format_number(summary_stats['total_cases']),
        delta=f"{summary_stats['yoy_change']:+.1f}% YoY"
    )

with col2:
    st.metric(
        label="Total Deaths",
        value=utils.format_number(summary_stats['total_deaths']),
        delta=None
    )

with col3:
    st.metric(
        label="Countries Affected",
        value=summary_stats['countries_affected'],
        delta=None
    )

with col4:
    st.metric(
        label="Avg Prevalence Rate",
        value=f"{summary_stats['avg_prevalence']:.1f}",
        delta=None,
        help="Per 100,000 population"
    )

st.markdown("---")

# Main Map
st.markdown("## 🗺️ Geographic Distribution")
map_fig = viz.create_africa_map(df, selected_disease, selected_year)
st.plotly_chart(map_fig, use_container_width=True)

# Two-column layout for additional insights
col_left, col_right = st.columns(2)

with col_left:
    st.markdown("### 📈 Top Affected Countries")
    top_countries_fig = viz.create_top_countries_chart(summary_stats)
    st.plotly_chart(top_countries_fig, use_container_width=True)

with col_right:
    st.markdown("### 📉 Cases Over Time")
    time_series_fig = viz.create_time_series_chart(df, metric='cases')
    st.plotly_chart(time_series_fig, use_container_width=True)

# Demographics Section
if show_demographics:
    st.markdown("---")
    st.markdown("## 👥 Demographic Analysis")
    
    demo_col1, demo_col2 = st.columns(2)
    
    with demo_col1:
        st.markdown("### Age Distribution")
        age_fig = viz.create_age_distribution_chart(df, selected_year)
        st.plotly_chart(age_fig, use_container_width=True)
    
    with demo_col2:
        st.markdown("### Pregnancy Impact")
        pregnancy_fig = viz.create_pregnancy_impact_chart(df, selected_year)
        st.plotly_chart(pregnancy_fig, use_container_width=True)
    
    # Family size statistics
    st.markdown("### 👨‍👩‍👧‍👦 Family Size Insights")
    year_data = df[df['year'] == selected_year]
    avg_family_size = year_data['avg_family_size'].mean()
    
    st.info(f"""
    **Average Family Size in Affected Households:** {avg_family_size:.1f} members
    
    Larger family sizes can contribute to disease transmission within households.
    This metric helps public health officials design family-centered intervention programs.
    """)

# Trends Section
if show_trends:
    st.markdown("---")
    st.markdown("## 📊 Trend Analysis")
    
    # Generate monthly trend data for a selected country
    sample_country = 'NGA'  # Nigeria as example
    monthly_data = data_fetcher.generate_time_series_data(
        selected_disease, 
        sample_country, 
        period='monthly',
        years=2
    )
    
    monthly_fig = viz.create_monthly_trend_chart(monthly_data)
    st.markdown(f"### Monthly Trend - {config.AFRICAN_COUNTRIES[sample_country]}")
    st.plotly_chart(monthly_fig, use_container_width=True)
    
    st.info("""
    **Seasonal Patterns:** Many diseases show seasonal variations due to climate factors like rainfall and temperature.
    Understanding these patterns helps in planning preventive campaigns and resource allocation.
    """)

# Comparative Analysis
if show_comparative:
    st.markdown("---")
    st.markdown("## 🔍 Classical Epidemiological Analysis")
    st.markdown("*Time-tested visualizations used by public health pioneers*")
    
    # Create tabs for different classical visualization categories
    tab1, tab2, tab3, tab4 = st.tabs([
        "📊 Incidence & Patterns",
        "👥 Demographics & Gender",
        "🏙️ Urban/Rural & Mortality",
        "📈 Trends & Comparisons"
    ])
    
    with tab1:
        st.markdown("### Incidenc Heatmap (Country × Time)")
        st.caption("Classical epidemic surveillance - Shows how cases rise/fall over time across nations")
        heatmap_fig = viz.create_incidence_heatmap(df)
        st.plotly_chart(heatmap_fig, use_container_width=True)
        
        st.markdown("### Mortality vs Incidence Scatter Plot")
        st.caption("Reveals healthcare quality - High incidence + low mortality = good healthcare access")
        mortality_scatter = viz.create_mortality_vs_incidence_scatter(df, selected_year)
        st.plotly_chart(mortality_scatter, use_container_width=True)
    
    with tab2:
        st.markdown("### Age Pyramid with Disease Overlay")
        st.caption("Traditional demographic analysis - Shows which age groups suffer most")
        age_pyramid = viz.create_age_pyramid(df, selected_year)
        st.plotly_chart(age_pyramid, use_container_width=True)
        
        st.markdown("### Gender Disparity Analysis")
        st.caption("Sex-based disease distribution patterns")
        gender_chart = viz.create_gender_disparity_chart(df, selected_year)
        st.plotly_chart(gender_chart, use_container_width=True)
    
    with tab3:
        st.markdown("### Urban vs Rural Disease Distribution")
        st.caption("Infrastructure & lifestyle effects - historically vital for TB and sanitation-linked diseases")
        urban_rural_fig = viz.create_urban_rural_comparison(df, selected_year)
        st.plotly_chart(urban_rural_fig, use_container_width=True)
        
        st.markdown("### Excess Mortality Analysis")
        st.caption("Hidden impact beyond reported numbers - gold standard for crisis assessment")
        excess_mortality = viz.create_excess_mortality_chart(df, selected_year)
        st.plotly_chart(excess_mortality, use_container_width=True)
    
    with tab4:
        st.markdown("### Seasonal Trend Analysis (Multi-Year)")
        st.caption("Climate impact on disease patterns - traditionally used for cholera, malaria, influenza")
        seasonal_fig = viz.create_seasonal_trend_multiyear(df)
        st.plotly_chart(seasonal_fig, use_container_width=True)
        
        st.markdown("### Small Multiples: Country Comparison")
        st.caption("Classic epidemiology tool - easy side-by-side trend comparison")
        small_multiples = viz.create_small_multiples(df, countries_to_show=9)
        st.plotly_chart(small_multiples, use_container_width=True)
        
        st.markdown("### Disease Burden Over Time")
        st.caption("Stacked area chart for policy prioritization")
        burden_chart = viz.create_disease_burden_stacked_area(df)
        st.plotly_chart(burden_chart, use_container_width=True)
    
    st.info("""
    **Classical Public Health Philosophy:** 
    These time-tested visualizations represent decades of epidemic intelligence gathering. 
    Public health systems never relied on fancy dashboards - they relied on:
    * **Maps** to SEE disease distribution
    * **Curves** to ANTICIPATE outbreaks  
    * **Tables** to VERIFY data accuracy
    * **Comparisons** to DECIDE interventions
    
    Modern tools only accelerate what these classical visuals taught us long ago.
    """)

# Data Explorer (expandable)
with st.expander("📋 Explore Raw Data"):
    st.markdown("### Detailed Data Table")
    
    # Filter for selected year
    display_df = df[df['year'] == selected_year].copy()
    display_df = display_df.sort_values('cases', ascending=False)
    
    # Format for display
    display_columns = [
        'country', 'cases', 'deaths', 'prevalence_rate',
        'age_0_5', 'age_18_45', 'pregnancy_affected', 'avg_family_size'
    ]
    
    st.dataframe(
        display_df[display_columns],
        use_container_width=True,
        hide_index=True
    )
    
    # Download button
    csv = display_df.to_csv(index=False)
    st.download_button(
        label="📥 Download Data (CSV)",
        data=csv,
        file_name=f"{selected_disease}_{selected_year}_data.csv",
        mime="text/csv"
    )

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #607D8B; padding: 2rem 0;'>
    <p><strong>Disease Tracking Dashboard for Africa</strong></p>
    <p>Built with ❤️ to support public health initiatives across the continent</p>
    <p>Data visualization powered by Plotly | Framework: Streamlit</p>
</div>
""", unsafe_allow_html=True)

# Inspirational message
st.markdown("""
<div style='background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%); 
            padding: 2rem; border-radius: 12px; text-align: center; color: white;
            margin: 2rem 0;'>
    <h3 style='margin: 0; color: white;'>💚 Together We Can Make a Difference</h3>
    <p style='margin-top: 1rem; font-size: 1.1rem;'>
        Every data point represents a life. Through better tracking and analysis, 
        we empower healthcare workers and policymakers to save lives and build healthier communities.
    </p>
</div>
""", unsafe_allow_html=True)
