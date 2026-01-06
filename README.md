# 🌍 Africa Disease Tracker

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://your-app-url.streamlit.app)

A comprehensive, production-ready disease tracking system for Africa featuring interactive maps, WHO API integration, and 10+ classical epidemiological visualizations.

![Dashboard Preview](https://img.shields.io/badge/Status-Production%20Ready-success)
![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-1.31%2B-red)

---

## 🎯 Features

### Core Capabilities
- 🗺️ **Interactive Disease Maps** - Choropleth maps showing disease prevalence across 54 African countries
- 📊 **10+ Classical Visualizations** - Time-tested public health charts used by epidemiologists
- 🦟 **Multi-Disease Support** - Malaria, HIV/AIDS, Tuberculosis, COVID-19
- 👥 **Comprehensive Demographics** - Age groups, gender, family size, pregnancy data
- 📈 **Time-Series Analysis** - Daily/Monthly/Yearly trends with seasonal patterns
- 🌐 **WHO API Integration** - Real-time data from Global Health Observatory

### Classical Epidemiological Visualizations
1. ✅ Choropleth Disease Prevalence Map
2. ✅ Incidence Rate Heatmap (Country × Time)
3. ✅ Age Pyramid with Disease Overlay
4. ✅ Mortality vs Incidence Scatter Plot
5. ✅ Seasonal Trend Line (Multi-Year)
6. ✅ Small Multiples (Country-wise Comparisons)
7. ✅ Disease Burden Stacked Area Chart
8. ✅ Gender Disparity Analysis
9. ✅ Urban vs Rural Comparison
10. ✅ Excess Mortality Assessment

---

## 🚀 Quick Start

### Local Development

```bash
# Clone the repository
git clone https://github.com/yourusername/africa-disease-tracker.git
cd africa-disease-tracker

# Install dependencies
pip install -r requirements.txt

# Run the dashboard
streamlit run app.py
```

Dashboard will be available at **http://localhost:8501**

### Deploy to Streamlit Cloud

1. Push this repo to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Connect your GitHub account
4. Select this repository
5. Click "Deploy"

---

## 📁 Project Structure

```
africa-disease-tracker/
├── app.py                 # Main Streamlit application
├── config.py             # Configuration (diseases, countries, colors)
├── utils.py              # Utility functions & custom CSS
├── data_fetcher.py       # WHO API integration & data processing
├── visualizations.py     # Chart creation functions
├── requirements.txt      # Python dependencies
├── README.md            # This file
├── API_INFO.md          # API authentication guide
└── .streamlit/
    └── config.toml      # Streamlit configuration
```

---

## 🔑 API Information

### WHO Global Health Observatory (GHO) API
- **URL:** `https://ghoapi.azureedge.net/api`
- **Authentication:** ❌ Not required
- **Status:** ✅ Integrated

See [API_INFO.md](API_INFO.md) for optional data sources (IHME, CDC, World Bank).

---

## 🎨 Design Philosophy

Built on **classical public health principles**:
- **Maps** to SEE disease distribution
- **Curves** to ANTICIPATE outbreaks
- **Tables** to VERIFY data accuracy
- **Comparisons** to DECIDE interventions

Enhanced with modern interactivity, beautiful gradients, and smooth animations.

---

## 📊 Data Coverage

- **54 African Countries** with ISO3 codes
- **10 Years** of historical data (2015-2024)
- **5 Age Groups** demographic breakdown
- **Gender Analysis** (Male/Female distribution)
- **Geographic Splits** (Urban/Rural)
- **Health Outcomes** (Cases, deaths, prevalence rates)

---

## 🛠️ Technology Stack

- **Framework:** Streamlit
- **Visualizations:** Plotly Express & Plotly Graph Objects
- **Data Processing:** Pandas, NumPy
- **APIs:** WHO GHO, with fallback data generation
- **Styling:** Custom CSS with gradient backgrounds

---

## 📈 Use Cases

- **Policymakers** - Identify disease hotspots and allocate resources
- **Researchers** - Analyze trends and patterns
- **Healthcare Workers** - Plan interventions and campaigns
- **Public Health Officials** - Track disease burden over time
- **Educators** - Demonstrate epidemiological concepts

---

## 🤝 Contributing

Contributions welcome! Areas for enhancement:
- Additional disease indicators
- Real-time WHO API integration
- Vaccination coverage analysis
- Mobility flow maps
- Comorbidity network graphs

---

## 📄 License

MIT License - See LICENSE file for details

---

## 🌟 Acknowledgments

- WHO Global Health Observatory for disease data
- Classical epidemiologists whose methods we honor
- Public health workers across Africa

---

## 📞 Support

For issues or questions:
- Open an issue on GitHub
- Check [API_INFO.md](API_INFO.md) for data sources

---

**Built with ❤️ for public health in Africa**

*Every data point represents a life. Through better tracking and analysis, we empower healthcare workers and policymakers to save lives and build healthier communities.*
