# Playing Styles at the FIFA Women's World Cup 2023

**COMP714:17:VA Machine Learning, final project.** Mohammad Shaidujjaman · Instructor: Dr. Fuat Akal

This project groups the 235 outfield players who played at least 270 minutes at the 2023 Women's World Cup by playing style. It uses StatsBomb Open Data and scikit-learn. The notebook covers the full workflow: problem, data understanding (EDA), data preparation, modeling (PCA + k-means, Ward and Gaussian mixture clustering) and evaluation (validity indices, permutation baseline, bootstrap stability, sensitivity checks and a similar-player search).

## Files

| File | What it is |
| --- | --- |
| `WWC2023_Player_Style_Clustering.ipynb` | The project notebook, with every cell executed |
| `WWC2023_Player_Style_Clustering.pdf` | A printout of the notebook |
| `data/events.csv.gz`, `data/lineups.csv`, `data/matches.csv` | The data used by the notebook |
| `get_statsbomb_data.py` | The script that downloads the raw StatsBomb files and creates the three data files |
| `requirements.txt` | The Python packages the notebook needs |

## How to run

```bash
pip install -r requirements.txt
jupyter notebook WWC2023_Player_Style_Clustering.ipynb   # then Run All
```

The notebook reads the data from the `data/` folder. To download the data again from StatsBomb, run `python get_statsbomb_data.py`.

## Data and credit

The data is StatsBomb Open Data (FIFA Women's World Cup 2023), which StatsBomb publishes for free at https://github.com/statsbomb/open-data. StatsBomb asks users of the data to credit it as the source.

*This is student work prepared for educational purposes.*
