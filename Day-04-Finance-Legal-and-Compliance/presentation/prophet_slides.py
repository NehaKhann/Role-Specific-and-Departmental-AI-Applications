"""Apply the archived Prophet Colab evidence to Day 4 slides 172–173."""
import base64
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from pptx import Presentation
from commercial_tools import image, rule, setup, text

DOCS = "https://meta.github.io/prophet/"


def bar(slide, x, y, amount, scale, color):
    shape = slide.shapes.add_shape(1, round(x * 914400), round(y * 914400),
                                   round(amount * scale * 914400), 65000)
    from pptx.dml.color import RGBColor
    shape.fill.solid()
    shape.fill.fore_color.rgb = RGBColor.from_string(color)
    shape.line.fill.background()


def apply(deck, evidence, notebook):
    shots = evidence / "screenshots"
    cells = json.loads(notebook.read_text(encoding="utf8"))["cells"]
    historical = next(o["data"]["image/png"] for o in cells[4]["outputs"] if "image/png" in o.get("data", {}))
    a = setup(deck, 172, "Prophet | Backtesting financial forecasts",
        "Finance teams forecast revenue to plan budgets, spending and cash flow. Meta’s open-source Prophet library fits growth and seasonal patterns to dated observations.", DOCS,
        "Ran in Python on Google Colab: Prophet for the model, pandas for tables, NumPy for simulated data and arithmetic, Matplotlib for charts, scikit-learn for error metrics. The initial 36-month run (2023–2025, 24 training months) had a reported yearly-seasonality warning and automatically reduced candidate changepoints. The final notebook preserves the successful 60-month run; it does not contain the original warning log. Revised data: MYR 100,000 + MYR 2,500 per month + annual sine pattern with MYR 15,000 amplitude + normal noise with MYR 5,000 standard deviation, seed 42. The historical notebook chart has a stale title; only that title is cropped on the slide. The x-axis and executed table confirm 2021–2025. Training uses 48 months, holding out all 12 months of 2025. Daily and weekly components are disabled, yearly Fourier order is 3 and the model may change trend at up to 10 candidate points. Baseline uses 2024 values for their matching months. Prophet fit the intentionally planted trend and seasonality; the result is not general performance evidence. See screenshots 02–04 and the notebook.")
    text(a,"2021–2024 · FIT ON 48 MONTHS",.84,2.72,5.7,.26,13,True,True)
    text(a,"2025 · SCORE 12 WITHHELD MONTHS",7.04,2.72,5.4,.26,13,True,True)
    rule(a,.84,3.05,5.69,"168A78")
    rule(a,7.04,3.05,5.4,"B77950")
    text(a,"Revised history · 60 synthetic months",.84,3.19,5.65,.25,12,True,True)
    with TemporaryDirectory() as temp:
        path = Path(temp)/"historical.png"
        path.write_bytes(base64.b64decode(historical))
        from PIL import Image
        with Image.open(path) as im:
            cutoff = (0, 28, im.width, im.height)
        image(a,path,.84,3.48,5.92,1.43,cutoff)
    text(a,"2025 actual vs Prophet · saved Colab plot",.84,4.96,5.8,.24,12,True,True)
    image(a,shots/"03_holdout_chart.png",.84,5.24,5.87,1.46)
    text(a,"Holdout sample · Jan 2025 · MYR",7.04,3.19,5.35,.26,12,True,True)
    text(a,"Actual 221,718.09   |   Prophet 217,455.26   |   Error +4,262.83",7.04,3.49,5.45,.35,12)
    image(a,shots/"04_model_comparison.png",7.04,3.87,5.36,.78,(45,8,467,119))
    text(a,"Mean absolute error (MAE) fell 88.59%. Root mean squared error (RMSE), which weights large misses more, fell 87.71%. Lower is better.",7.04,4.76,5.38,.62,13)
    bar(a,7.04,5.47,31902.47,.000075,"B77950")
    bar(a,7.04,5.61,3641.57,.000075,"168A78")
    text(a,"MAE · prior-year month vs Prophet",9.55,5.44,2.79,.43,10)
    text(a,"Initial fit had 24 training months and seasonality warnings. Revised fit uses 48, yearly order 3 and 10 possible trend-change points. Daily and weekly cycles are off.",7.04,5.9,5.4,.81,12)

    b = setup(deck, 173, "Prophet | Forecast and crisis simulation",
        "Refit on all 60 synthetic months through December 2025, then forecast January–March 2026. These estimates extend beyond the dataset, with no actuals to compare.", DOCS,
        "The saved point forecasts and default 80% model-based uncertainty intervals are shown. The interval is not a guarantee; reruns may change bounds because uncertainty is simulated. January forecast MYR 248,982.53; at 70% the simulated revenue is MYR 174,287.77 and shortfall MYR 74,694.76. Lower estimate MYR 243,989.74. This hypothetical customer loss is not an observed event or financial loss. Prophet generates the estimate; a deterministic Python condition prints the warning. Managers may adjust spending and cash-flow plans after investigation. No deployed alert system, integration into FinGuard, or protection from unforeseeable disruptions was demonstrated. Results depend on historical quality and assumptions. See screenshots 06–08 and the notebook.")
    text(b,"Saved forecast · MYR point estimates and 80% model intervals",.83,2.73,7.1,.27,13,True,True)
    image(b,shots/"06_formatted_future_forecast.png",.83,3.03,7.05,1.05,(24,8,581,139))
    image(b,shots/"07_future_forecast_chart.png",.83,4.14,7.05,2.03)
    text(b,"Lower and upper estimates form a model-based range, without guaranteed coverage.",.84,6.27,7.09,.36,11)
    text(b,"What if a major customer leaves?",8.01,2.73,4.45,.3,14,True,True)
    text(b,"January × 70% = RM 174,287.77.\nForecast less simulation = RM 74,694.76 shortfall.",8.01,3.07,4.45,.61,13)
    image(b,shots/"08_crisis_simulation.png",8.01,3.7,4.43,1.21,(8,7,610,195))
    text(b,"If simulated revenue < RM 243,989.74, Python prints a warning.",8.01,5.05,4.45,.51,13,True,True)
    text(b,"The loss is simulated. The notebook printed a warning. There was no deployed alert or automatic budget change.",8.01,5.67,4.45,.71,12)
    text(b,"Historical data → Prophet estimate → Python rule → Finance investigates and decides whether to adjust the budget",.84,6.66,11.69,.18,10,True,True)


if __name__ == "__main__":
    source,evidence,notebook,target=map(Path,sys.argv[1:])
    deck=Presentation(source)
    apply(deck,evidence,notebook)
    deck.save(target)
