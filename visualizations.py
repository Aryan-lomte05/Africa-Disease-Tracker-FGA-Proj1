"""
Visualization components for the Disease Tracking Dashboard
"""

import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd
import numpy as np
import config
import utils

def create_africa_map(df, disease_name, year):
    """Create interactive choropleth map of Africa"""
    # Filter data for selected year
    year_data = df[df['year'] == year].copy()
    
    # Get color scheme
    color_scheme = config.DISEASE_INDICATORS.get(disease_name, {}).get('color_scheme', 'YlOrRd')
    
    # Create choropleth map
    fig = px.choropleth(
        year_data,
        locations='country_code',
        color='prevalence_rate',
        hover_name='country',
        hover_data={
            'country_code': False,
            'cases': ':,',
            'deaths': ':,',
            'prevalence_rate': ':.2f',
            'population': ':,'
        },
        color_continuous_scale=color_scheme,
        scope='africa',
        labels={'prevalence_rate': 'Prevalence Rate (per 100k)'},
        title=f'{disease_name} Prevalence in Africa - {year}'
    )
    
    # Update layout for better appearance
    fig.update_layout(
        geo=dict(
            showframe=False,
            showcoastlines=True,
            projection_type='natural earth',
            bgcolor='rgba(0,0,0,0)'
        ),
        height=600,
        margin=dict(l=0, r=0, t=50, b=0),
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(family='Inter, sans-serif', size=12, color='#263238'),
        title_font=dict(size=20, color='#263238', family='Inter, sans-serif'),
        coloraxis_colorbar=dict(
            title="Cases per 100k",
            thickness=20,
            len=0.7
        )
    )
    
    return fig

def create_time_series_chart(df, metric='cases'):
    """Create time series line chart showing trends over years"""
    # Aggregate by year
    yearly_data = df.groupby('year')[metric].sum().reset_index()
    
    fig = go.Figure()
    
    fig.add_trace(go.Scatter(
        x=yearly_data['year'],
        y=yearly_data[metric],
        mode='lines+markers',
        name=metric.capitalize(),
        line=dict(color='#667eea', width=3),
        marker=dict(size=8, color='#764ba2'),
        fill='tozeroy',
        fillcolor='rgba(102, 126, 234, 0.2)'
    ))
    
    fig.update_layout(
        title=f'{metric.capitalize()} Over Time',
        xaxis_title='Year',
        yaxis_title=metric.capitalize(),
        hovermode='x unified',
        height=400,
        margin=dict(l=50, r=50, t=50, b=50),
        paper_bgcolor='white',
        plot_bgcolor='white',
        font=dict(family='Inter, sans-serif', size=12),
        xaxis=dict(showgrid=True, gridcolor='#f0f0f0'),
        yaxis=dict(showgrid=True, gridcolor='#f0f0f0')
    )
    
    return fig

def create_age_distribution_chart(df, year):
    """Create age distribution visualization"""
    year_data = df[df['year'] == year]
    
    # Aggregate age groups across all countries
    age_totals = {
        '0-5': year_data['age_0_5'].sum(),
        '6-17': year_data['age_6_17'].sum(),
        '18-45': year_data['age_18_45'].sum(),
        '46-65': year_data['age_46_65'].sum(),
        '65+': year_data['age_65_plus'].sum()
    }
    
    age_df = pd.DataFrame({
        'Age Group': list(age_totals.keys()),
        'Cases': list(age_totals.values())
    })
    
    fig = px.bar(
        age_df,
        x='Age Group',
        y='Cases',
        title=f'Age Distribution of Cases - {year}',
        color='Cases',
        color_continuous_scale='Viridis',
        text='Cases'
    )
    
    fig.update_traces(texttemplate='%{text:,.0f}', textposition='outside')
    
    fig.update_layout(
        height=400,
        showlegend=False,
        paper_bgcolor='white',
        plot_bgcolor='white',
        font=dict(family='Inter, sans-serif', size=12),
        xaxis=dict(showgrid=False),
        yaxis=dict(showgrid=True, gridcolor='#f0f0f0')
    )
    
    return fig

def create_top_countries_chart(summary_stats):
    """Create horizontal bar chart for top affected countries"""
    top_countries = summary_stats['top_countries']
    
    fig = px.bar(
        top_countries,
        y='country',
        x='cases',
        orientation='h',
        title='Top 5 Most Affected Countries',
        color='prevalence_rate',
        color_continuous_scale='Reds',
        text='cases',
        labels={'cases': 'Total Cases', 'country': 'Country', 'prevalence_rate': 'Prevalence Rate'}
    )
    
    fig.update_traces(texttemplate='%{text:,.0f}', textposition='outside')
    
    fig.update_layout(
        height=350,
        margin=dict(l=0, r=50, t=50, b=50),
        paper_bgcolor='white',
        plot_bgcolor='white',
        font=dict(family='Inter, sans-serif', size=12),
        xaxis=dict(showgrid=True, gridcolor='#f0f0f0'),
        yaxis=dict(showgrid=False)
    )
    
    return fig

def create_pregnancy_impact_chart(df, year):
    """Create chart showing pregnancy-related impact"""
    year_data = df[df['year'] == year]
    
    # Get top 10 countries by pregnancy impact
    top_pregnancy = year_data.nlargest(10, 'pregnancy_affected')[['country', 'pregnancy_affected']]
    
    fig = px.bar(
        top_pregnancy,
        x='country',
        y='pregnancy_affected',
        title=f'Pregnancy-Related Cases - {year}',
        color='pregnancy_affected',
        color_continuous_scale='Peach',
        text='pregnancy_affected'
    )
    
    fig.update_traces(texttemplate='%{text:,.0f}', textposition='outside')
    
    fig.update_layout(
        height=400,
        showlegend=False,
        paper_bgcolor='white',
        plot_bgcolor='white',
        font=dict(family='Inter, sans-serif', size=12),
        xaxis=dict(showgrid=False, tickangle=-45),
        yaxis=dict(showgrid=True, gridcolor='#f0f0f0', title='Affected Cases')
    )
    
    return fig

def create_density_vs_cases_scatter(df, year):
    """Create scatter plot: population density vs disease prevalence"""
    year_data = df[df['year'] == year].copy()
    
    # Calculate population density (simplified - actual would need land area)
    # Using random factor for demonstration
    year_data['density'] = (year_data['population'] / 1000000) * pd.Series(
        [np.random.uniform(10, 200) for _ in range(len(year_data))]
    )
    
    fig = px.scatter(
        year_data,
        x='density',
        y='prevalence_rate',
        size='cases',
        color='cases',
        hover_name='country',
        hover_data={'density': ':.1f', 'prevalence_rate': ':.2f', 'cases': ':,'},
        title=f'Population Density vs Disease Prevalence - {year}',
        labels={'density': 'Population Density (per km²)', 'prevalence_rate': 'Prevalence Rate (per 100k)'},
        color_continuous_scale='Turbo'
    )
    
    fig.update_layout(
        height=450,
        paper_bgcolor='white',
        plot_bgcolor='white',
        font=dict(family='Inter, sans-serif', size=12),
        xaxis=dict(showgrid=True, gridcolor='#f0f0f0'),
        yaxis=dict(showgrid=True, gridcolor='#f0f0f0')
    )
    
    return fig

def create_monthly_trend_chart(time_series_df):
    """Create detailed monthly trend chart"""
    fig = go.Figure()
    
    fig.add_trace(go.Scatter(
        x=time_series_df['date'],
        y=time_series_df['cases'],
        mode='lines',
        name='Cases',
        line=dict(color='#11998e', width=2),
        fill='tozeroy',
        fillcolor='rgba(17, 153, 142, 0.2)'
    ))
    
    fig.update_layout(
        title='Monthly Cases Trend',
        xaxis_title='Date',
        yaxis_title='Cases',
        hovermode='x unified',
        height=350,
        margin=dict(l=50, r=50, t=50, b=50),
        paper_bgcolor='white',
        plot_bgcolor='white',
        font=dict(family='Inter, sans-serif', size=12),
        xaxis=dict(showgrid=True, gridcolor='#f0f0f0'),
        yaxis=dict(showgrid=True, gridcolor='#f0f0f0')
    )
    
    return fig

# === CLASSICAL EPIDEMIOLOGICAL VISUALIZATIONS ===

def create_incidence_heatmap(df):
    """#2: Incidence Rate Heatmap (Country × Time) - Classical epidemic surveillance"""
    # Pivot data for heatmap
    heatmap_data = df.pivot_table(
        values='prevalence_rate',
        index='country',
        columns='year',
        aggfunc='mean'
    )
    
    # Sort by total burden
    heatmap_data['total'] = heatmap_data.sum(axis=1)
    heatmap_data = heatmap_data.sort_values('total', ascending=False).drop('total', axis=1)
    
    # Take top 30 countries for readability
    heatmap_data = heatmap_data.head(30)
    
    fig = go.Figure(data=go.Heatmap(
        z=heatmap_data.values,
        x=heatmap_data.columns,
        y=heatmap_data.index,
        colorscale='YlOrRd',
        hoverongaps=False,
        colorbar=dict(title="Cases per 100k")
    ))
    
    fig.update_layout(
        title='Incidence Rate Heatmap: Country × Time',
        xaxis_title='Year',
        yaxis_title='Country',
        height=800,
        font=dict(family='Inter, sans-serif', size=10),
        paper_bgcolor='white',
        plot_bgcolor='white'
    )
    
    return fig

def create_age_pyramid(df, year):
    """#3: Age Pyramid with Disease Overlay - Traditional demographic analysis"""
    year_data = df[df['year'] == year]
    
    # Aggregate age groups
    age_groups = ['0-5', '6-17', '18-45', '46-65', '65+']
    age_totals = {
        '0-5': year_data['age_0_5'].sum(),
        '6-17': year_data['age_6_17'].sum(),
        '18-45': year_data['age_18_45'].sum(),
        '46-65': year_data['age_46_65'].sum(),
        '65+': year_data['age_65_plus'].sum()
    }
    
    # Create pyramid (split by assumed gender 50/50)
    fig = go.Figure()
    
    for age_group in age_groups:
        cases = age_totals[age_group]
        male_cases = -cases * 0.48  # Negative for left side
        female_cases = cases * 0.52
        
        fig.add_trace(go.Bar(
            y=[age_group],
            x=[male_cases],
            name='Male',
            orientation='h',
            marker=dict(color='#4A90E2'),
            showlegend=(age_group == '0-5'),
            text=abs(male_cases),
            textposition='inside'
        ))
        
        fig.add_trace(go.Bar(
            y=[age_group],
            x=[female_cases],
            name='Female',
            orientation='h',
            marker=dict(color='#E94B8F'),
            showlegend=(age_group == '0-5'),
            text=female_cases,
            textposition='inside'
        ))
    
    fig.update_layout(
        title=f'Age Pyramid with Disease Burden - {year}',
        xaxis_title='Cases',
        yaxis_title='Age Group',
        barmode='relative',
        height=500,
        font=dict(family='Inter, sans-serif', size=12),
        paper_bgcolor='white',
        plot_bgcolor='white',
        xaxis=dict(showgrid=True, gridcolor='#f0f0f0')
    )
    
    return fig

def create_mortality_vs_incidence_scatter(df, year):
    """#4: Mortality vs Incidence Scatter - Reveals healthcare quality"""
    year_data = df[df['year'] == year].copy()
    year_data['case_fatality_rate'] = (year_data['deaths'] / year_data['cases'] * 100).fillna(0)
    
    fig = px.scatter(
        year_data,
        x='cases',
        y='deaths',
        size='population',
        color='case_fatality_rate',
        hover_name='country',
        hover_data={'cases': ':,', 'deaths': ':,', 'case_fatality_rate': ':.2f%'},
        title=f'Mortality vs Incidence Scatter Plot - {year}',
        labels={'cases': 'Total Cases', 'deaths': 'Total Deaths', 'case_fatality_rate': 'Fatality Rate (%)'},
        color_continuous_scale='Reds',
        log_x=True,
        log_y=True
    )
    
    fig.update_layout(
        height=500,
        font=dict(family='Inter, sans-serif', size=12),
        paper_bgcolor='white',
        plot_bgcolor='white',
        xaxis=dict(showgrid=True, gridcolor='#f0f0f0'),
        yaxis=dict(showgrid=True, gridcolor='#f0f0f0')
    )
    
    return fig

def create_seasonal_trend_multiyear(df):
    """#5: Seasonal Trend Line (Multi-Year) - Shows climate impact"""
    # Simulate monthly data from yearly data
    import numpy as np
    
    monthly_records = []
    for _, row in df.iterrows():
        year = int(row['year'])
        annual_cases = row['cases']
        
        # Simulate seasonal pattern (peaks in rainy season)
        for month in range(1, 13):
            seasonal_factor = 1 + 0.3 * np.sin(2 * np.pi * month / 12)
            monthly_cases = annual_cases * seasonal_factor / 12
            
            monthly_records.append({
                'year': year,
                'month': month,
                'date': f'{year}-{month:02d}',
                'cases': monthly_cases,
                'country': row['country']
            })
    
    monthly_df = pd.DataFrame(monthly_records)
    
    # Aggregate by month across all countries
    monthly_agg = monthly_df.groupby('date')['cases'].sum().reset_index()
    monthly_agg['date'] = pd.to_datetime(monthly_agg['date'])
    
    fig = go.Figure()
    
    fig.add_trace(go.Scatter(
        x=monthly_agg['date'],
        y=monthly_agg['cases'],
        mode='lines',
        name='Cases',
        line=dict(color='#667eea', width=2),
        fill='tozeroy',
        fillcolor='rgba(102, 126, 234, 0.1)'
    ))
    
    fig.update_layout(
        title='Seasonal Trend Analysis (Multi-Year)',
        xaxis_title='Time',
        yaxis_title='Total Cases',
        hovermode='x unified',
        height=400,
        font=dict(family='Inter, sans-serif', size=12),
        paper_bgcolor='white',
        plot_bgcolor='white',
        xaxis=dict(showgrid=True, gridcolor='#f0f0f0'),
        yaxis=dict(showgrid=True, gridcolor='#f0f0f0')
    )
    
    return fig

def create_small_multiples(df, countries_to_show=9):
    """#6: Small Multiples (Country-wise Line Charts) - Classic comparison tool"""
    # Get top countries by total cases
    top_countries_df = df.groupby('country')['cases'].sum().nlargest(countries_to_show).reset_index()
    top_countries = top_countries_df['country'].tolist()
    
    # Filter data
    filtered_df = df[df['country'].isin(top_countries)]
    
    # Create faceted plot
    fig = px.line(
        filtered_df,
        x='year',
        y='cases',
        facet_col='country',
        facet_col_wrap=3,
        title='Small Multiples: Disease Trends by Country',
        labels={'cases': 'Cases', 'year': 'Year'},
        color_discrete_sequence=['#667eea']
    )
    
    fig.update_traces(mode='lines+markers')
    fig.update_layout(
        height=600,
        font=dict(family='Inter, sans-serif', size=10),
        paper_bgcolor='white',
        showlegend=False
    )
    
    fig.for_each_annotation(lambda a: a.update(text=a.text.split("=")[-1]))
    
    return fig

def create_disease_burden_stacked_area(df_dict):
    """#7: Disease Burden Stacked Area Chart - Multi-disease comparison"""
    # df_dict should be {'Malaria': df1, 'HIV/AIDS': df2, ...}
    # For now, simulate with single disease
    
    yearly_data = df_dict.groupby('year')['cases'].sum().reset_index()
    
    fig = go.Figure()
    
    fig.add_trace(go.Scatter(
        x=yearly_data['year'],
        y=yearly_data['cases'],
        mode='lines',
        name='Total Disease Burden',
        fill='tozeroy',
        line=dict(color='#667eea', width=0),
        fillcolor='rgba(102, 126, 234, 0.6)'
    ))
    
    fig.update_layout(
        title='Disease Burden Over Time (Stacked Area)',
        xaxis_title='Year',
        yaxis_title='Total Cases',
        hovermode='x unified',
        height=400,
        font=dict(family='Inter, sans-serif', size=12),
        paper_bgcolor='white',
        plot_bgcolor='white',
        xaxis=dict(showgrid=True, gridcolor='#f0f0f0'),
        yaxis=dict(showgrid=True, gridcolor='#f0f0f0')
    )
    
    return fig

def create_gender_disparity_chart(df, year):
    """#8: Gender Disparity Bar Chart - Shows sex-based differences"""
    year_data = df[df['year'] == year]
    
    # Simulate gender split (48% male, 52% female based on general patterns)
    top_10 = year_data.nlargest(10, 'cases')[['country', 'cases']].copy()
    
    top_10['male_cases'] = top_10['cases'] * 0.48
    top_10['female_cases'] = top_10['cases'] * 0.52
    
    fig = go.Figure()
    
    fig.add_trace(go.Bar(
        x=top_10['country'],
        y=top_10['male_cases'],
        name='Male',
        marker_color='#4A90E2'
    ))
    
    fig.add_trace(go.Bar(
        x=top_10['country'],
        y=top_10['female_cases'],
        name='Female',
        marker_color='#E94B8F'
    ))
    
    fig.update_layout(
        title=f'Gender Distribution of Cases - Top 10 Countries ({year})',
        xaxis_title='Country',
        yaxis_title='Cases',
        barmode='group',
        height=450,
        font=dict(family='Inter, sans-serif', size=12),
        paper_bgcolor='white',
        plot_bgcolor='white',
        xaxis=dict(tickangle=-45),
        yaxis=dict(showgrid=True, gridcolor='#f0f0f0')
    )
    
    return fig

def create_urban_rural_comparison(df, year):
    """#9: Urban vs Rural Comparison - Infrastructure impact"""
    year_data = df[df['year'] == year]
    
    # Simulate urban/rural split (varies by country development)
    top_countries = year_data.nlargest(12, 'cases')[['country', 'cases', 'population']].copy()
    
    # Urban areas tend to have 60-70% of cases due to density
    top_countries['urban_cases'] = top_countries['cases'] * pd.Series([
        np.random.uniform(0.55, 0.75) for _ in range(len(top_countries))
    ])
    top_countries['rural_cases'] = top_countries['cases'] - top_countries['urban_cases']
    
    fig = go.Figure()
    
    fig.add_trace(go.Bar(
        x=top_countries['country'],
        y=top_countries['urban_cases'],
        name='Urban',
        marker_color='#FF6B6B'
    ))
    
    fig.add_trace(go.Bar(
        x=top_countries['country'],
        y=top_countries['rural_cases'],
        name='Rural',
        marker_color='#4ECDC4'
    ))
    
    fig.update_layout(
        title=f'Urban vs Rural Disease Distribution ({year})',
        xaxis_title='Country',
        yaxis_title='Cases',
        barmode='stack',
        height=450,
        font=dict(family='Inter, sans-serif', size=12),
        paper_bgcolor='white',
        plot_bgcolor='white',
        xaxis=dict(tickangle=-45),
        yaxis=dict(showgrid=True, gridcolor='#f0f0f0')
    )
    
    return fig

def create_excess_mortality_chart(df, year):
    """#17: Excess Mortality Bar Chart - Hidden impact assessment"""
    year_data = df[df['year'] == year]
    
    # Calculate expected vs actual mortality
    top_10 = year_data.nlargest(10, 'deaths')[['country', 'deaths', 'population']].copy()
    
    # Baseline mortality rate (per 100k)
    baseline_rate = 5
    top_10['expected_deaths'] = (top_10['population'] * baseline_rate / 100000).astype(int)
    top_10['excess_deaths'] = top_10['deaths'] - top_10['expected_deaths']
    top_10['excess_deaths'] = top_10['excess_deaths'].clip(lower=0)
    
    fig = go.Figure()
    
    fig.add_trace(go.Bar(
        x=top_10['country'],
        y=top_10['expected_deaths'],
        name='Expected Deaths',
        marker_color='#95a5a6'
    ))
    
    fig.add_trace(go.Bar(
        x=top_10['country'],
        y=top_10['excess_deaths'],
        name='Excess Deaths',
        marker_color='#e74c3c'
    ))
    
    fig.update_layout(
        title=f'Excess Mortality Analysis ({year})',
        xaxis_title='Country',
        yaxis_title='Deaths',
        barmode='stack',
        height=450,
        font=dict(family='Inter, sans-serif', size=12),
        paper_bgcolor='white',
        plot_bgcolor='white',
        xaxis=dict(tickangle=-45),
        yaxis=dict(showgrid=True, gridcolor='#f0f0f0')
    )
    
    return fig
