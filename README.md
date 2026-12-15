# CY PLAN 101 — Group 16 | Track B
## San Francisco Muni Reliability Analysis

### Project Overview

This project examines Muni schedule reliability in San Francisco using March 2025 weekday transit observations and 2024 American Community Survey (ACS) data.

By integrating transit performance with spatial and demographic data, the analysis explores relationships between transit delays, time of day, household income, vehicle access, and transit dependence.

## 1. Data Sources

| Source | Description |
|---|---|
| [511 SF Bay Transit Data](https://511.org/open-data) | March 2025 historical GTFS transit observations |
| [2024 ACS 5-Year Census API](https://api.census.gov/data/2024/acs/acs5.html) | San Francisco Census tract demographics |
| U.S. Census Bureau Geographic Data | Census tract boundaries for spatial analysis |

The historical GTFS feed uses the parameters `operator_id=RG` and `historic=2025-03-so`.

Large datasets are provided in the submission ZIP file and are excluded from the GitHub repository.

## 2. Setup and Installation

### 2.1 Clone the Repository

```bash
git clone https://github.com/SNORLAX223/CYPLAN101_Project_G16.git
cd CYPLAN101_Project_G16
```

### 2.2 Install Dependencies

From the project root, run:

```bash
pip install -r requirements.txt
```

### 2.3 Prepare the Data

Extract the supplied GTFS files into:

```text
data/march_2025_gtfs/
```

### 2.4 Configure API Keys

Create a `.env` file in the project root with the following variables:

```env
API_KEY=your_511_api_key
CENSUS_API_KEY=your_census_api_key
```

API keys can be obtained from:

- [511 SF Bay Open Data](https://511.org/open-data)
- [U.S. Census API Key Registration](https://api.census.gov/data/key_signup.html)

The `.env` file and local data directory are excluded from version control through `.gitignore`.

**Do not commit API credentials to GitHub.**

## 3. Running the Analysis

### Step 1 — Process the Data

Open [`notebooks/data_pipeline.ipynb`](notebooks/data_pipeline.ipynb) and select **Kernel → Restart & Run All**.

The pipeline executes the following notebooks in order:

| Notebook | Description |
|---|---|
| `data_exploration.ipynb` | Clean and process GTFS transit observations |
| `census_data_exploration.ipynb` | Process Census demographics and stop catchment areas |
| `combined_dataframe.ipynb` | Aggregate transit delays and integrate demographic estimates |

Processed datasets are saved in `data/processed/`.

The root-level [`main.ipynb`](main.ipynb) also provides a consolidated workflow for GTFS data cleaning, Census data retrieval, and stop catchment processing.

### Step 2 — Generate Visualizations

Open [`notebooks/final_analysis.ipynb`](notebooks/final_analysis.ipynb) and select **Kernel → Restart & Run All**.

The notebook produces the charts, maps, and statistical comparisons used in the final analysis.

Generated outputs are saved in:

- [`visualizations/figures/`](visualizations/figures/) — Charts and statistical visualizations
- [`visualizations/maps/`](visualizations/maps/) — Geographic and interactive maps

## 4. Spatial Analysis

Spatial analysis is conducted using GeoPandas to examine the geographic relationship between Muni reliability and neighborhood demographics.

| Component | Method |
|---|---|
| Coordinate reference system | EPSG:32610 — UTM Zone 10N |
| Stop catchment radius | 400 meters |
| Demographic estimation | Area-weighted Census tract intersection |
| Spatial join | `gpd.sjoin()` |
| Geographic units | Muni stops and Census tracts |

The analysis incorporates median household income, household vehicle access, and public transit commuting characteristics to examine potential disparities in transit reliability.

## 5. Repository Structure

```text
CYPLAN101_Project_G16/
├── notebooks/
│   ├── data_pipeline.ipynb
│   ├── data_exploration.ipynb
│   ├── census_data_exploration.ipynb
│   ├── combined_dataframe.ipynb
│   └── final_analysis.ipynb
│
├── src/
│   └── __init__.py
│
├── visualizations/
│   ├── figures/
│   └── maps/
│
├── data/                       # Local data, excluded from GitHub
│   ├── march_2025_gtfs/
│   └── processed/
│
├── main.ipynb
├── Group_16_midterm.pdf
├── index.md
├── requirements.txt
├── .gitignore
└── README.md
```

## 6. Project Materials

| Resource | Description |
|---|---|
| [Project Website](https://snorlax223.github.io/CYPLAN101_Project_G16/) | Project narrative and analysis |
| [Midterm Report](Group_16_midterm.pdf) | Preliminary research and methodology |
| [Main Notebook](main.ipynb) | Consolidated data processing |
| [Final Analysis](notebooks/final_analysis.ipynb) | Final analysis and visualizations |
| [Figures](visualizations/figures/) | Exported charts |
| [Maps](visualizations/maps/) | Exported geographic visualizations |

## 7. Contributors

**CY PLAN 101 — Group 16**

- [SNORLAX223](https://github.com/SNORLAX223)
- [johnlukegonzalesberkeley](https://github.com/johnlukegonzalesberkeley)
- [thtjs0076](https://github.com/thtjs0076)
- [yuhuan130](https://github.com/yuhuan130)

---

University of California, Berkeley | CY PLAN 101 | Group 16
