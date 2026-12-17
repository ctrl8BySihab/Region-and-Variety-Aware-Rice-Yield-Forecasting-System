# Region- and Variety-Aware Rice Yield Forecasting System

Forecasts rice yield across 27 regions of Bangladesh and 8 rice varieties (Aus, Amon and Boro, each Local, HYV, Hybrid and so on) from 2016–2023 weather data (temperature, rainfall, humidity) and cultivated area. It compares statistical, machine-learning and hybrid models.

## Project layout

```
data/
  2016.xlsx … 2023.xlsx          # per-year merged dataset (Region, Rice Type, Area, Yield, Temp, Rain, Humidity)
  Merged_dataset_final.xlsx      # all years combined
  final_cleaned_dataset_no_dummy_all_normalization_3decimal.xlsx   # cleaned, encoded, normalized: model input
  final_dataset_with_simulated_features00.xlsx                     # same + simulated soil/fertilizer/irrigation/NDVI
  Region Label encoded .xlsx     # Region -> Region_encoded mapping
  extracted/
    weather/                     # seasonal weather averages extracted from BMD PDFs
    crop_yield/                  # rice yield tables extracted from BBS PDFs
src/
  extraction/                    # PDF -> Excel extraction scripts
  models/                        # forecasting models
results/                         # plots and metrics.txt per model (regenerate with src/run_all.py)
```

## Setup

Tested on Python 3.12.

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate

pip install -r requirements.txt
```

## Run a model

Each model trains on the first 80% of rows (sorted by year), tests on the last 20%, and prints MAE, MSE and RMSE. Most also show plots.

```bash
python src/models/xgboost_model.py
python src/models/random_forest.py
python src/models/catboost_model.py
python src/models/sarima.py                 # ETS model (statsmodels)
python src/models/ewma.py
python src/models/prophet_model.py
python src/models/hybrid_xgboost_sarima.py
python src/models/hybrid_xgboost_lstm.py
```

To run every model without opening plot windows, and save each model's plots and `metrics.txt` to `results/<model>/`:

```bash
python src/run_all.py
```

## Re-extract data from source PDFs

The source PDFs are not included. Pass the PDF and the output file:

```bash
python src/extraction/temperature.py "2022 temp.pdf" data/extracted/weather/temperature_output_2022.xlsx
python src/extraction/humidity.py    "2022 humidity.pdf" data/extracted/weather/humidity_output_2022.xlsx
python src/extraction/rainfall.py    "2022 rainfall.pdf" data/extracted/weather/rainfall_output_2022.xlsx
python src/extraction/boro_temperature.py "2022 temp merged.pdf" data/extracted/weather/boro_temperature_output_2022.xlsx
python src/extraction/boro_humidity.py    "2022 humidity merged.pdf" data/extracted/weather/boro_humidity_output_2022.xlsx
python src/extraction/boro_rainfall.py    "2022 rainfall merged.pdf" data/extracted/weather/boro_rainfall_output_2022.xlsx
python src/extraction/crop_yield.py         "2015 crops.pdf" data/extracted/crop_yield/rice_yield_2015.xlsx
python src/extraction/crop_yield_ordered.py "2017 Crop.pdf"  data/extracted/crop_yield/rice_yield_2017.xlsx
python src/extraction/inspect_pdf.py "2017 Crop.pdf"   # print raw text and tables of the first 5 pages
```
