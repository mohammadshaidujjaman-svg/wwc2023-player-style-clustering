# Exploratory Data Analysis: FIFA Women's World Cup 2023 (StatsBomb Open Data)

**Mohammad Shaidujjaman** · COMP714:17:VA: Machine Learning · Dr. Fuat Akal

This repository contains the exploratory data analysis (EDA) phase of a machine learning project that will group outfield football players by **playing style** (passing, carrying, shooting and defending profiles) to support recruitment decisions. **No models are trained in this phase.**

## Files

| File | Description |
| --- | --- |
| `StatsBomb_WWC2023_EDA.ipynb` | The EDA notebook. All cells have been run, and each step is explained. |
| `StatsBomb_WWC2023_EDA.pdf` | A printout of the notebook. |
| `get_statsbomb_data.py` | Script that downloads the data from StatsBomb Open Data (run it in Google Colab). |
| `data/events.csv.gz` | 226,118 on-ball events from all 64 matches. |
| `data/lineups.csv` | Player lineups and on/off times. |
| `data/matches.csv` | Match information and final scores. |
| `player_features.csv` | Output: the analysis-ready table of 26 features for 235 players. |

## What the notebook covers

1. Data dictionary, sizes, types and key checks
2. Data quality: duplicates, joins, out-of-pitch coordinates, structural vs. real missing values
3. Cleaning: removing penalty shoot-outs, filling in blank pass outcomes ("Complete") and pressure flags, clipping coordinates
4. Validation: goals rebuilt from the events match all 64 official scores
5. Ten charts: missing-value structure, event mix, team xG vs goals, match tempo, shot map, pass completion by zone, minutes played, feature distributions, correlations, and position profiles
6. Reconstruction of minutes played. Adding up lineup spells fails validation in extra-time matches, so a robust on/off method with imputation is used instead.
7. Per-90 player features, imputation of undefined rates, skew-reducing transformations, standardisation, outlier and redundancy checks

## How to run

```bash
pip install pandas numpy matplotlib jupyter
jupyter notebook StatsBomb_WWC2023_EDA.ipynb
```

## Data source

StatsBomb. (2023). *StatsBomb open data: FIFA Women's World Cup 2023* [Data set]. GitHub. https://github.com/statsbomb/open-data

StatsBomb provides this data free of charge for research and asks to be credited as the source.
