# Disease Data API Information

## 1. WHO Global Health Observatory (GHO) API
**URL:** https://ghoapi.azureedge.net/api
**Authentication:** ❌ No authentication required
**Format:** JSON, XML
**Coverage:** Global health statistics including Africa
**Example Endpoint:** `https://ghoapi.azureedge.net/api/MALARIA_EST_CASES`

### How to Use:
```python
import requests
response = requests.get('https://ghoapi.azureedge.net/api/MALARIA_EST_CASES')
data = response.json()
```

---

## 2. IHME Global Burden of Disease (GBD) API
**URL:** http://ghdx.healthdata.org/gbd-results-tool
**Authentication:** ⚠️ Requires registration (FREE)
**Sign up:** http://www.healthdata.org/gbd/data-input-sources
**Format:** CSV download via web interface
**Coverage:** Comprehensive disease burden data by country, age, sex

### Notes:
- No direct REST API, but offers bulk CSV downloads
- Excellent for comorbidity and risk factor data
- Best source for DALYs (Disability-Adjusted Life Years)

---

## 3. Africa CDC API
**URL:** https://africacdc.org/
**Authentication:** ⚠️ May require partnership/access request
**Coverage:** Africa-specific disease surveillance

---

## 4. Disease Data from Our World in Data
**URL:** https://github.com/owid/owid-datasets
**Authentication:** ❌ No authentication (GitHub public repos)
**Format:** CSV files on GitHub
**Coverage:** Curated disease datasets with historical data

### Example:
```python
import pandas as pd
url = 'https://raw.githubusercontent.com/owid/owid-datasets/master/datasets/...'
df = pd.read_csv(url)
```

---

## 5. UN Data API
**URL:** http://data.un.org/
**Authentication:** ❌ No authentication
**Format:** CSV, JSON
**Coverage:** Health statistics, demographics

---

## 6. World Bank Health Data API
**URL:** https://data.worldbank.org/topic/health
**API Docs:** https://datahelpdesk.worldbank.org/knowledgebase/articles/889392-about-the-indicators-api-documentation
**Authentication:** ❌ No authentication required
**Format:** JSON, XML

### Example:
```python
# Get health expenditure data for African countries
url = 'https://api.worldbank.org/v2/country/KEN;NGA;ZAF/indicator/SH.XPD.CHEX.PC.CD?format=json'
```

---

## 7. CDC Global Health API (Limited)
**URL:** https://data.cdc.gov/browse?category=Global+Health
**Authentication:** ⚠️ App token recommended (free)
**Format:** JSON, CSV

---

## Current Implementation Status

### ✅ Working Without Auth:
- WHO GHO API (implemented in `data_fetcher.py`)
- Fallback to generated sample data (realistic patterns)

### 🔄 To Add (If You Provide API Keys):
- IHME GBD data (needs registration)
- Africa CDC (needs partnership)
- CDC Global (needs app token)

---

## Recommended Approach

For the **1-hour timeline**, I've implemented:
1. **Primary:** WHO GHO API (no auth required)
2. **Fallback:** Statistically realistic sample data generator
3. **Structure:** Ready to plug in real APIs when you get access

### To Add Real APIs Later:
Just provide the API keys/tokens and I'll integrate them into `data_fetcher.py`

---

## Next Steps for You:

1. **No action needed for basic version** - WHO API works without auth
2. **For enhanced data** - Register at:
   - IHME: http://www.healthdata.org/ (FREE)
   - CDC: https://data.cdc.gov/ (FREE app token)
3. **Share credentials** - I'll integrate them immediately
