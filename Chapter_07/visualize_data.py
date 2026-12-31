# SPDX-License-Identifier: MIT
## @file visualize_data.py
# @brief AI from the Ground Up - Chapter 7.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

"""Chapter 7: reproducible plots of synthetic motor readings."""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

HERE = Path(__file__).resolve().parent
COLORS = {"A":"#147D82", "B":"#355D9A", "C":"#C07532"}
MARKERS = {"A":"o", "B":"s", "C":"^"}

## @brief Load motor_readings.csv and add prediction, residual and absolute-error columns.
#  @return DataFrame of readings.
def load_data():
    d = pd.read_csv(HERE / "motor_readings.csv")
    d["predicted_temp_c"] = 20 + 0.4*d["load_percent"]
    d["residual_c"] = d["observed_temp_c"] - d["predicted_temp_c"]
    d["abs_error_c"] = d["residual_c"].abs()
    return d

## @brief Create a figure and axes in the chapter's standard size.
#  @return Tuple (figure, axes).
def make_axes():
    return plt.subplots(figsize=(7.1, 3.6), layout="constrained")

## @brief Plot observed temperature against load for each motor, with the prediction line.
#  @param d  Readings DataFrame.
#  @return Matplotlib figure.
def scatter(d):
    fig, ax = make_axes()
    sns.scatterplot(data=d, x="load_percent", y="observed_temp_c",
                    hue="motor_id", style="motor_id", palette=COLORS,
                    markers=MARKERS, ax=ax, s=52, alpha=.8)
    x = np.array([25, 100])
    ax.plot(x, 20+.4*x, "--", color="#26394A", label="Fixed prediction")
    ax.set(xlabel="Motor load (%)", ylabel="Simulated temperature (°C)")
    ax.legend(title="Motor / model", loc="upper left")
    return fig

## @brief Plot temperature histograms with 10 and 5 degree bins side by side.
#  @param d  Readings DataFrame.
#  @return Matplotlib figure.
def histogram(d):
    fig, axes = plt.subplots(1, 2, figsize=(7.1, 3.4),
                             sharey=True, layout="constrained")
    for ax, edges, label in zip(axes, [np.arange(20,71,10), np.arange(20,71,5)],
                                ["10 °C bins","5 °C bins"]):
        ax.hist(d["observed_temp_c"], bins=edges, color="#147D82",
                edgecolor="white")
        ax.set(title=label, xlabel="Temperature (°C)", xlim=(20,70))
    axes[0].set_ylabel("Count")
    return fig

## @brief Plot residuals for each motor as box plots with the individual points.
#  @param d  Readings DataFrame.
#  @return Matplotlib figure.
def boxplot(d):
    fig, ax = make_axes()
    sns.boxplot(data=d, x="motor_id", y="residual_c", color="#A5D7D5",
                order=["A","B","C"], ax=ax)
    sns.stripplot(data=d, x="motor_id", y="residual_c", order=["A","B","C"],
                  jitter=False, color="#26394A", alpha=.5, size=4, ax=ax)
    ax.axhline(0, color="#526475", linestyle="--", linewidth=1)
    ax.set(xlabel="Motor identifier", ylabel="Residual: actual − predicted (°C)")
    return fig

## @brief Plot the mean absolute error for each motor as labeled bars.
#  @param d  Readings DataFrame.
#  @return Matplotlib figure.
def bar(d):
    summary = d.groupby("motor_id")["abs_error_c"].mean()
    fig, ax = make_axes()
    bars = ax.bar(summary.index, summary, color=[COLORS[k] for k in summary.index],
                  width=.56)
    ax.bar_label(bars, fmt="%.2f", padding=4)
    ax.set(xlabel="Motor identifier", ylabel="MAE (°C)", ylim=(0,2.4))
    return fig

## @brief Plot mean observed temperature against load for each motor.
#  @param d  Readings DataFrame.
#  @return Matplotlib figure.
def means(d):
    g = d.groupby(["motor_id","load_percent"], as_index=False)["observed_temp_c"].mean()
    fig, ax = make_axes()
    for motor, rows in g.groupby("motor_id"):
        ax.plot(rows["load_percent"], rows["observed_temp_c"],
                marker=MARKERS[motor], color=COLORS[motor], label=motor)
    ax.set(xlabel="Motor load (%)", ylabel="Mean temperature (°C)",
           xticks=[25,50,75,100])
    ax.legend(title="Motor")
    return fig

## @brief Plot the correlation matrix of load, observed, predicted and residual values.
#  @param d  Readings DataFrame.
#  @return Matplotlib figure.
def correlation(d):
    fields = ["load_percent","observed_temp_c","predicted_temp_c","residual_c"]
    corr = d[fields].corr()
    corr.index = corr.columns = ["Load", "Observed", "Predicted", "Residual"]
    fig, ax = plt.subplots(figsize=(5.7,3.8), layout="constrained")
    sns.heatmap(corr, annot=True, fmt=".2f", vmin=-1, vmax=1, center=0,
                cmap="vlag", square=True, ax=ax, cbar_kws={"label":"Pearson r"})
    ax.tick_params(axis="x", rotation=0)
    ax.tick_params(axis="y", rotation=0)
    return fig

## @brief Plot residuals against predicted temperature.
#  @param d  Readings DataFrame.
#  @return Matplotlib figure.
def residuals(d):
    fig, ax = make_axes()
    sns.scatterplot(data=d, x="predicted_temp_c", y="residual_c",
                    hue="motor_id", style="motor_id", palette=COLORS,
                    markers=MARKERS, ax=ax, s=48, alpha=.8)
    ax.axhline(0, linestyle="--", color="#26394A")
    ax.set(xlabel="Predicted temperature (°C)",
           ylabel="Residual: actual − predicted (°C)")
    ax.legend(title="Motor", loc="upper right")
    return fig

## @brief Plot y = x squared to show a strong pattern with zero correlation.
#  @return Matplotlib figure.
def nonlinear():
    x = np.arange(-3,4)
    y = x**2
    fig, ax = make_axes()
    ax.scatter(x,y, s=55, color="#147D82")
    ax.set(xlabel="x", ylabel="y = x²", xticks=x,
           title=f"Pearson r = {np.corrcoef(x,y)[0,1]:.2f}")
    return fig

PLOTS = {"scatter":scatter,"histogram":histogram,"boxplot":boxplot,
         "bar":bar,"means":means,"correlation":correlation,"residuals":residuals}

## @brief Create every Chapter 7 figure and save it in the figures folder.
def main():
    sns.set_theme(style="whitegrid", font_scale=.9)
    d = load_data()
    folder = HERE / "figures"
    folder.mkdir(exist_ok=True)
    for name, func in PLOTS.items():
        fig = func(d)
        fig.savefig(folder / f"{name}.png", dpi=200, facecolor="white")
        plt.close(fig)
    fig = nonlinear()
    fig.savefig(folder / "nonlinear.png", dpi=200, facecolor="white")
    plt.close(fig)
    print("Rows:", len(d))
    print("Mean residual by motor:", d.groupby("motor_id")["residual_c"].mean().to_dict())
    print("MAE by motor:", d.groupby("motor_id")["abs_error_c"].mean().to_dict())
    print("Correlation matrix:\n", d[["load_percent","observed_temp_c",
         "predicted_temp_c","residual_c"]].corr().round(4))
    print("Saved 8 figures.")

if __name__ == "__main__":
    main()
