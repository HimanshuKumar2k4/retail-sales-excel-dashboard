# Retail Sales & Excel Dashboard

Analyze revenue, profit, average order value, refunds and monthly/category trends.

AI-assisted portfolio case study using deterministic synthetic data. No client or employer records.

## Reproduce

```bash
pip install -r requirements.txt
python run.py
python -m unittest discover -s tests -v
```

## Preview

![Analysis chart](outputs/retail_trend.png)

## Results

See [report](outputs/retail.html), [metrics](outputs/metrics.json), and the CSV outputs. The HTML is the packaged report snapshot; the Python script regenerates analytical outputs.

Open the editable Excel dashboard in outputs/Retail_Sales_Excel_Dashboard.xlsx. The interactive HTML report is included in outputs/retail.html. The Python script regenerates its analytical tables, chart and metrics, not the Excel workbook.

Originally developed in the [analytics portfolio lab](https://github.com/HimanshuKumar2k4/portfolio/tree/main/analytics-lab).

## Validation

5 project-specific automated tests passed locally.
