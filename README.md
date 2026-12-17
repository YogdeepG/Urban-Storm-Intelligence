# Urban Storm Impact & Street Obstruction Intelligence

## 1. Project Overview

Urban Storm Impact & Street Obstruction Intelligence is a data engineering and analytics project focused on understanding urban service complaints and weather conditions in New York City.

The project combines NYC 311 public complaint records with NOAA historical weather observations. The collected data is processed through a Bronze, Silver and Gold architecture and used to develop an interactive dashboard.

The main purpose is to identify areas with frequent street obstruction complaints and explore how weather conditions relate to public service requests.

## 2. Business Objectives

### Objective 1: Municipal Maintenance Prioritisation

The first objective focuses on identifying areas that experience a high number of street obstruction-related complaints.

Key activities:
- Analyse obstruction complaints across NYC boroughs.
- Identify frequently reported obstruction categories.
- Compare complaint volumes across different boroughs.
- Support data-driven municipal maintenance prioritisation.

### Objective 2: Weather Impact Analysis

The second objective explores the relationship between weather conditions and public complaints.

Key activities:
- Analyse rainfall, snowfall and temperature observations.
- Calculate daily and monthly weather summaries.
- Compare monthly weather indicators with complaint volumes.
- Explore potential relationships using correlation analysis.

## 3. Data Sources

### NYC 311 Service Requests

- Source: NYC Open Data.
- Dataset: 311 Service Requests.
- Data access: NYC Open Data API.
- Records collected: 1,000,000.
- Storage: PostgreSQL.
- Purpose: Analyse public complaints, borough distribution, complaint categories and street obstruction reports.

Dataset URL: https://data.cityofnewyork.us/resource/erm2-nwe9.json

### NOAA GHCN-Daily Weather Data

- Source: NOAA National Centers for Environmental Information.
- Dataset: Global Historical Climatology Network Daily (GHCN-Daily).
- Weather stations selected: 73.
- Weather observations processed: 1,734,303.
- Storage: MinIO object storage.
- Weather indicators: Precipitation, snowfall, snow depth, maximum temperature and minimum temperature.

Dataset URL: https://www.ncei.noaa.gov/pub/data/ghcn/daily/

## 4. Data Architecture

The project follows a Medallion Architecture consisting of three layers.

### Bronze Layer
Stores the original collected datasets.

- NYC 311 raw complaint data.
- NOAA GHCN-Daily archive and station information.

### Silver Layer
Contains processed and cleaned data.

- NYC 311 cleaned complaint records.
- NOAA weather observations for selected stations.
- Standardised dates, measurements and relevant fields.

### Gold Layer
Contains aggregated and analysis-ready datasets.

NYC 311 Gold outputs:
- Complaints by borough.
- Complaints by complaint type.
- Monthly complaint counts.
- Complaints by agency.
- Average resolution time.
- Street obstruction complaints by borough.
- Street obstruction complaint types.

NOAA Gold outputs:
- Daily weather summaries.
- Monthly weather summaries.
- Precipitation summaries.

Additional analytical output:
- Storm impact analysis combining monthly weather indicators and complaint counts.

## 5. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data processing and pipeline development |
| Pandas | Data cleaning and analysis |
| PostgreSQL | Structured complaint data storage |
| MinIO | Object storage |
| Docker | Containerisation |
| Docker Compose | Service management |
| Streamlit | Interactive dashboard |
| Git | Version control |

## 6. Project Features

- Collection of large public datasets.
- Processing of more than one million records per source.
- Bronze, Silver and Gold data architecture.
- Structured database storage using PostgreSQL.
- Object storage using MinIO.
- Weather and complaint data analysis.
- Street obstruction analysis by borough.
- Automated pipeline execution.
- Pipeline execution logging.
- Gold-layer data quality checks.
- Interactive Streamlit dashboard.

## 7. Dashboard

The Streamlit dashboard includes the following analytical sections:

1. NYC 311 complaint overview.
2. Complaint distribution by borough.
3. Top complaint types.
4. Monthly complaint trends.
5. Agency and resolution-time analysis.
6. Weather impact analysis.
7. Weather and complaint correlation.
8. Street obstruction analysis.

The dashboard is designed to provide an overview of both business objectives through visualisations and summary statistics.

## 8. Pipeline Automation

The project includes a Python automation script that executes the major ingestion, transformation, analysis, storage and validation steps.

Main automation file:

`automation/run_pipeline.py`

The pipeline uses individual Python scripts for:
- NYC 311 data cleaning and aggregation.
- NOAA weather processing.
- Gold dataset generation.
- Weather impact analysis.
- Street obstruction analysis.
- Uploading processed datasets to MinIO.
- Gold data quality validation.

Pipeline execution logs are maintained in:

`logs/pipeline_log.csv`

## 9. Data Quality and Monitoring

Data quality checks are used to examine:
- Missing values.
- Duplicate records.
- Number of rows and columns.
- Empty datasets.
- Errors encountered while reading output files.

The quality report is generated as:

`logs/gold_quality_report.csv`

Missing weather measurements are retained rather than automatically replaced with zero, since an unrecorded measurement does not necessarily mean that no weather event occurred.

## 10. Project Limitations

- Some NOAA daily weather measurements contain missing values.
- The current storm impact analysis has only nine matching months between the available complaint and weather summaries.
- Correlation analysis is exploratory and does not establish a causal relationship between weather and complaint volumes.
- The obstruction analysis depends on the complaint categories and keywords selected during processing.
- The selected NOAA