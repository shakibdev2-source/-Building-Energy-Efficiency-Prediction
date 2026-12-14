<p align="center">
  <img src="banner.svg" width="100%" alt="Building Energy Efficiency Prediction" />
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/scikit--learn-ML-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white" alt="scikit-learn" />
  <img src="https://img.shields.io/badge/statsmodels-Inference-4B8BBE?style=for-the-badge" alt="statsmodels" />
  <img src="https://img.shields.io/badge/Targets-Heating%20%7C%20Cooling-FF5E3A?style=for-the-badge" alt="Targets" />
  <img src="https://img.shields.io/badge/Dataset-UCI%20%23242-1E88E5?style=for-the-badge" alt="UCI" />
</p>

<p align="center">
  <b>A group research and implementation project</b> that estimates the heating and cooling energy requirements of buildings from architectural and structural characteristics using <b>Multiple Linear Regression</b>, compared against regularized, nonlinear, and tree-based models.
</p>

<p align="center">
  <a href="#overview"><b>Overview</b></a> &nbsp;•&nbsp;
  <a href="#problem--novelty"><b>Novelty</b></a> &nbsp;•&nbsp;
  <a href="#dataset"><b>Dataset</b></a> &nbsp;•&nbsp;
  <a href="#methodology"><b>Methodology</b></a> &nbsp;•&nbsp;
  <a href="#results"><b>Results</b></a> &nbsp;•&nbsp;
  <a href="#visual-gallery"><b>Gallery</b></a> &nbsp;•&nbsp;
  <a href="#how-to-run"><b>Run</b></a> &nbsp;•&nbsp;
  <a href="#project-contributors"><b>Team</b></a>
</p>

<br/>

<table align="center">
  <tr>
    <td align="center" width="200"><h1>768</h1><sub><b>SIMULATED BUILDINGS</b></sub></td>
    <td align="center" width="200"><h1>8</h1><sub><b>INPUT FEATURES</b></sub></td>
    <td align="center" width="200"><h1>2</h1><sub><b>TARGETS: HEATING, COOLING</b></sub></td>
    <td align="center" width="200"><h1>0.92 / 0.88</h1><sub><b>OLS R² (HEATING / COOLING)</b></sub></td>
  </tr>
</table>

<br/>

## Quick Start
```bash
pip install pandas numpy scikit-learn statsmodels seaborn matplotlib scipy openpyxl ucimlrepo
cd "Shakib Building Energy Efficiency Prediction"
python energy_efficiency_prediction.py
```

<img width="100%" src="divider.svg" alt="divider" />

## Overview
Heating and cooling account for a large share of a building's energy use, and design decisions such as shape, wall area, glazing, and height determine those loads long before construction. **Multiple Linear Regression** turns these design choices into interpretable coefficients, showing how many kWh/m² each characteristic adds or removes.

<table>
  <tr>
    <td width="25%" valign="top"><b>Goal</b><br/><sub>Predict heating load and cooling load from eight architectural inputs</sub></td>
    <td width="25%" valign="top"><b>Model</b><br/><sub>Separate OLS regressions with Ridge, LASSO, polynomial, and interaction extensions</sub></td>
    <td width="25%" valign="top"><b>Benchmark</b><br/><sub>Mean predictor, compactness-only regression, Decision Tree, Random Forest</sub></td>
    <td width="25%" valign="top"><b>Analysis</b><br/><sub>VIF, F-test, adjusted R², coefficient CIs, residual diagnostics, multi-output comparison</sub></td>
  </tr>
</table>

### Research at a Glance
<table>
  <tr>
    <td width="33%" valign="top"><b>Research Question</b><br/><sub>How do building shape, wall area, roof area, glazing, height, and orientation influence heating and cooling loads, and what does an interpretable model lose to nonlinear models?</sub></td>
    <td width="33%" valign="top"><b>Approach</b><br/><sub>Correlation, VIF, and LASSO feature selection; OLS baselines per target; polynomial, interaction, Ridge extensions; 80:20 split and 10-fold cross-validation.</sub></td>
    <td width="33%" valign="top"><b>Main Finding</b><br/><sub>Overall height and glazing area dominate both loads. Linear OLS explains 92% (heating) and 88% (cooling) of variance; polynomial terms and tree models add further gains.</sub></td>
  </tr>
</table>

<img width="100%" src="divider.svg" alt="divider" />

## Problem & Novelty
The task is to predict the heating and cooling requirements of buildings from architectural and structural characteristics. The novelty lies in examining how **building shape, wall area, roof area, glazing characteristics, and orientation** influence energy efficiency through an interpretable statistical model.

> **Regression type:** Multiple Linear Regression with two continuous targets (heating load and cooling load). A separate model is built for each target.

<img width="100%" src="divider.svg" alt="divider" />

## Dataset
| Item | Details |
|:---|:---|
| **Source** | UCI Machine Learning Repository, [*Energy Efficiency Dataset*](https://archive.ics.uci.edu/dataset/242/energy+efficiency) (ID `242`) |
| **Records** | 768 simulated building configurations, no missing values, no duplicates |
| **Targets** | `Y1` heating load and `Y2` cooling load (kWh/m²) |

| Code | Feature | Description |
|:-:|:---|:---|
| X1 | `relative_compactness` | Building compactness |
| X2 | `surface_area` | Total surface area (m²) |
| X3 | `wall_area` | Wall area (m²) |
| X4 | `roof_area` | Roof area (m²) |
| X5 | `overall_height` | Overall height (3.5 m or 7.0 m) |
| X6 | `orientation` | Orientation (2 to 5), one-hot encoded |
| X7 | `glazing_area` | Glazing area fraction (0, 0.10, 0.25, 0.40) |
| X8 | `glazing_distribution` | Glazing area distribution (0 to 5), one-hot encoded |

> [!NOTE]
> **Ethics and privacy:** The dataset contains simulated building information and does not involve personal or sensitive information. The original dataset contributors are acknowledged (see Citation).

<img width="100%" src="divider.svg" alt="divider" />

## Methodology

```mermaid
flowchart LR
    A[UCI Energy<br/>Efficiency Data] --> B[Distribution and<br/>Collinearity Checks]
    B --> C[Feature Selection<br/>Corr + VIF + LASSO]
    C --> D[80:20 Split]
    D --> E[OLS per Target<br/>+ Extensions]
    D --> F[Baselines<br/>Mean, Single-var, DT, RF]
    E --> G[10-Fold CV and<br/>Test Evaluation]
    F --> G
    G --> H[F-test and CIs<br/>Residuals<br/>Multi-output Check]
    style A fill:#FF5E3A,color:#fff,stroke:none
    style E fill:#9B3FA6,color:#fff,stroke:none
    style H fill:#1E88E5,color:#fff,stroke:none
```

<details open>
<summary><b>Preprocessing & Feature Selection</b></summary>
<br/>

- Distribution, correlation, and multicollinearity checks; one-hot encoding of orientation and glazing distribution
- Standardization of features for Ridge, LASSO, and coefficient comparison
- Nonlinearity check of glazing area and building height against both loads

| Method | Outcome |
|:---|:---|
| **Correlation analysis** | `relative_compactness` and `surface_area` are almost perfectly correlated (r = -0.992); roof area and height also correlate strongly (r = -0.973) |
| **Variance Inflation Factor** | `surface_area` and `roof_area` removed (VIF above 10) |
| **LASSO regression** | Zeroes only `orientation_4` for heating and nothing for cooling |
</details>

<details open>
<summary><b>Models & Extensions</b></summary>
<br/>

| Category | Models |
|:---|:---|
| **Baseline model** | Ordinary Least Squares, one model per target |
| **Extensions** | Ridge, LASSO, degree-2 polynomial regression, glazing area × orientation interaction terms, Ridge on polynomial + interaction terms |
| **Multi-output approach** | Joint Ridge, Decision Tree, and Random Forest fitted on both targets at once |
| **Baselines** | Mean-value predictor, single-variable regression on relative compactness, Decision Tree, Random Forest |
</details>

<details open>
<summary><b>Evaluation</b></summary>
<br/>

- 80:20 train-test split (614 training, 154 test buildings) and 10-fold cross-validation
- RMSE, MAE, R², and adjusted R² for both targets
- F-test of overall significance and coefficient confidence intervals (statsmodels)
- Residual analysis: residuals vs. fitted, histogram, Q-Q plot
</details>

<img width="100%" src="divider.svg" alt="divider" />

## Results

### Held-out Test Set (20%, n = 154)
**Heating load**
| Model | RMSE | MAE | R² | Adj. R² |
|:---|:---:|:---:|:---:|:---:|
| Mean baseline | 10.238 | 9.272 | -0.0055 | -0.0055 |
| Single variable (compactness) | 8.230 | 6.552 | 0.3503 | 0.3460 |
| **OLS** | 2.942 | 2.197 | 0.9170 | 0.9099 |
| Ridge | 2.945 | 2.196 | 0.9168 | 0.9097 |
| LASSO | 2.953 | 2.196 | 0.9164 | 0.9092 |
| OLS + polynomial | 2.600 | 1.794 | 0.9351 | 0.9242 |
| OLS + interactions | 2.949 | 2.202 | 0.9166 | 0.9075 |
| OLS + polynomial + interactions | 2.600 | 1.793 | 0.9351 | 0.9225 |
| Ridge + polynomial + interactions | 2.033 | 1.500 | 0.9603 | 0.9526 |
| Decision Tree | **0.486** | **0.338** | **0.9977** | **0.9975** |
| Random Forest | 0.526 | 0.358 | 0.9973 | 0.9971 |

**Cooling load**
| Model | RMSE | MAE | R² | Adj. R² |
|:---|:---:|:---:|:---:|:---:|
| Mean baseline | 9.666 | 8.742 | -0.0084 | -0.0084 |
| Single variable (compactness) | 7.703 | 6.265 | 0.3596 | 0.3554 |
| **OLS** | 3.156 | 2.229 | 0.8925 | 0.8834 |
| Ridge | 3.164 | 2.236 | 0.8920 | 0.8828 |
| LASSO | 3.167 | 2.234 | 0.8917 | 0.8825 |
| OLS + polynomial | 2.876 | 2.062 | 0.9107 | 0.8958 |
| OLS + interactions | 3.155 | 2.227 | 0.8925 | 0.8809 |
| OLS + polynomial + interactions | 2.883 | 2.058 | 0.9103 | 0.8928 |
| Ridge + polynomial + interactions | 2.522 | 1.781 | 0.9314 | 0.9179 |
| Decision Tree | 2.134 | 1.317 | 0.9508 | 0.9467 |
| **Random Forest** | **2.043** | **1.269** | **0.9549** | **0.9511** |

### 10-Fold Cross-Validation (R², mean ± std, training set)
| Model | Heating load | Cooling load |
|:---|:---:|:---:|
| Mean baseline | -0.0181 ± 0.0194 | -0.0179 ± 0.0170 |
| Single variable (compactness) | 0.3846 ± 0.0533 | 0.4029 ± 0.0628 |
| OLS | 0.9162 ± 0.0108 | 0.8762 ± 0.0193 |
| Ridge | 0.9163 ± 0.0106 | 0.8765 ± 0.0198 |
| LASSO | 0.9163 ± 0.0105 | 0.8766 ± 0.0202 |
| OLS + polynomial | 0.9346 ± 0.0092 | 0.8983 ± 0.0162 |
| OLS + interactions | 0.9153 ± 0.0103 | 0.8750 ± 0.0190 |
| OLS + polynomial + interactions | 0.9339 ± 0.0089 | 0.8973 ± 0.0155 |
| Ridge + polynomial + interactions | 0.9551 ± 0.0081 | 0.9188 ± 0.0100 |
| Decision Tree | 0.9962 ± 0.0009 | 0.9515 ± 0.0108 |
| **Random Forest** | **0.9974 ± 0.0004** | **0.9642 ± 0.0100** |

### Statistical Inference (OLS, training set)
| Target | F-statistic | p-value | R² | Adj. R² |
|:---|:---:|:---:|:---:|:---:|
| Heating load | 587.11 | < 0.001 | 0.9214 | 0.9198 |
| Cooling load | 383.96 | < 0.001 | 0.8846 | 0.8823 |

| Predictor | Heating coefficient (95% CI) | Cooling coefficient (95% CI) |
|:---|:---:|:---:|
| `overall_height` (per m) | 5.54 (5.13 to 5.94) | 5.60 (5.14 to 6.05) |
| `glazing_area` (per 1.0 fraction) | 17.37 (15.46 to 19.28) | 13.67 (11.50 to 15.85) |
| `relative_compactness` | not among the strongest | -17.90 (-25.42 to -10.39) |

### Separate vs. Multi-Output Models (test RMSE)
| Model | Heating (separate / joint) | Cooling (separate / joint) |
|:---|:---:|:---:|
| Ridge | 2.945 / 2.945 | 3.164 / 3.160 |
| Decision Tree | 0.486 / 0.486 | 2.134 / 2.185 |
| Random Forest | 0.526 / 0.513 | 2.043 / 2.163 |

### Key Findings
<table>
  <tr>
    <td width="33%" valign="top"><b>Height and glazing dominate</b><br/><sub>Tall buildings (7.0 m) average 31.3 kWh/m² heating versus 13.3 for 3.5 m buildings. Mean heating load rises from 14.3 to 25.4 as glazing area grows from 0 to 0.40.</sub></td>
    <td width="33%" valign="top"><b>Compact shapes cool better</b><br/><sub>Relative compactness has a strongly negative effect on cooling load, but it is almost perfectly collinear with surface area (r = -0.992), so surface area and roof area were removed.</sub></td>
    <td width="33%" valign="top"><b>Nonlinear terms help</b><br/><sub>Polynomial terms cut test RMSE from 2.94 to 2.60 (heating) and 3.16 to 2.88 (cooling). Ridge on polynomial and interaction terms reaches R² 0.96 and 0.93.</sub></td>
  </tr>
  <tr>
    <td valign="top"><b>Interactions add little</b><br/><sub>Glazing area × orientation terms do not improve OLS (RMSE 2.949 vs. 2.942 for heating), so orientation modifies the glazing effect only weakly.</sub></td>
    <td valign="top"><b>Regularization is unnecessary</b><br/><sub>Ridge and LASSO match OLS because the VIF filter already removed collinear predictors.</sub></td>
    <td valign="top"><b>Trees are most accurate</b><br/><sub>Decision Tree and Random Forest reach R² 0.997 (heating) and 0.95 (cooling) on the test set; Random Forest is best in cross-validation for both targets.</sub></td>
  </tr>
</table>

> [!NOTE]
> Joint multi-output models perform almost identically to separate models. Residuals of the cooling model are mildly right-skewed (skewness 0.77), while the heating model is nearly symmetric (0.06). Detailed tables are in `Shakib Building Energy Efficiency Prediction/results/`, including `results_tables.md`; values may differ slightly across library versions.

<img width="100%" src="divider.svg" alt="divider" />

## Visual Gallery
<table>
  <tr>
    <td width="50%" valign="top" align="center"><b>Target Distributions</b><br/><br/><img src="Shakib%20Building%20Energy%20Efficiency%20Prediction/results/target_distributions.png" alt="Target distributions" /><br/><sub>Heating and cooling loads are bimodal, reflecting the two building heights.</sub></td>
    <td width="50%" valign="top" align="center"><b>Nonlinearity Check</b><br/><br/><img src="Shakib%20Building%20Energy%20Efficiency%20Prediction/results/nonlinearity_check.png" alt="Nonlinearity check" /><br/><sub>Loads versus compactness, glazing area, and height with group means.</sub></td>
  </tr>
  <tr>
    <td width="50%" valign="top" align="center"><b>Correlation Matrix</b><br/><br/><img src="Shakib%20Building%20Energy%20Efficiency%20Prediction/results/correlation_heatmap.png" alt="Correlation heatmap" /><br/><sub>Strong collinearity among compactness, surface area, roof area, and height.</sub></td>
    <td width="50%" valign="top" align="center"><b>Variance Inflation Factors</b><br/><br/><img src="Shakib%20Building%20Energy%20Efficiency%20Prediction/results/vif.png" alt="VIF" /><br/><sub>Initial VIF values (log scale) with the threshold of 10.</sub></td>
  </tr>
  <tr>
    <td width="50%" valign="top" align="center"><b>Model Comparison</b><br/><br/><img src="Shakib%20Building%20Energy%20Efficiency%20Prediction/results/model_comparison.png" alt="Model comparison" /><br/><sub>Test RMSE of every model for heating and cooling loads.</sub></td>
    <td width="50%" valign="top" align="center"><b>Predicted vs. Actual</b><br/><br/><img src="Shakib%20Building%20Energy%20Efficiency%20Prediction/results/predicted_vs_actual.png" alt="Predicted vs actual" /><br/><sub>Polynomial + interaction OLS and Random Forest on the test set.</sub></td>
  </tr>
  <tr>
    <td width="50%" valign="top" align="center"><b>OLS Coefficients</b><br/><br/><img src="Shakib%20Building%20Energy%20Efficiency%20Prediction/results/coefficients.png" alt="Coefficients" /><br/><sub>Standardized effects with 95% confidence intervals.</sub></td>
    <td width="50%" valign="top" align="center"><b>Residual Analysis</b><br/><br/><img src="Shakib%20Building%20Energy%20Efficiency%20Prediction/results/residual_analysis.png" alt="Residual analysis" /><br/><sub>Residuals vs. fitted, distribution, and Q-Q plots for both targets.</sub></td>
  </tr>
</table>

<img width="100%" src="divider.svg" alt="divider" />

## Limitations
> [!WARNING]
> A linear model cannot fully capture complex interactions between architectural features, and the dataset is **simulated**: the 768 buildings are systematic variations of a small set of base shapes. A random 80:20 split therefore places near-identical designs in both training and test sets, which favors tree models and may overstate real-world accuracy on unseen building designs.

**Reproducibility:** The original UCI dataset is cited, and the Python source code, preprocessing steps, model configurations, and evaluation results are shared in this repository.

## Repository Structure
```text
.
├── Shakib Building Energy Efficiency Prediction/
│   ├── energy_efficiency_prediction.py
│   ├── ENB2012_data.xlsx
│   ├── results/
│   │   ├── coefficients.png
│   │   ├── coefficients_cooling.csv
│   │   ├── coefficients_heating.csv
│   │   ├── correlation_heatmap.png
│   │   ├── cv_results.csv
│   │   ├── feature_selection.csv
│   │   ├── model_comparison.png
│   │   ├── multioutput_comparison.csv
│   │   ├── nonlinearity_check.png
│   │   ├── predicted_vs_actual.png
│   │   ├── residual_analysis.png
│   │   ├── results_tables.md
│   │   ├── target_distributions.png
│   │   ├── test_results.csv
│   │   └── vif.png
├── banner.svg
├── divider.svg
├── footer.svg
├── shakib.png
├── LICENSE
└── README.md
```

<img width="100%" src="divider.svg" alt="divider" />

## How to Run

**Step 1. Install dependencies**
```bash
pip install pandas numpy scikit-learn statsmodels seaborn matplotlib scipy openpyxl ucimlrepo
```

**Step 2. Add the dataset**

Place `ENB2012_data.xlsx` (or an `ENB2012*.csv`) next to the script. If none is found, the script downloads the dataset from UCI automatically.

**Step 3. Run the analysis**
```bash
cd "Shakib Building Energy Efficiency Prediction"
python energy_efficiency_prediction.py
```

**Step 4. Collect the outputs**

All tables (`.csv`, `.md`) and figures (`.png`) are written to the `Shakib Building Energy Efficiency Prediction/results/` folder.

<img width="100%" src="divider.svg" alt="divider" />

## Citation
If you use this work or the dataset, please cite the original dataset paper:

```bibtex
@article{tsanas2012accurate,
  title   = {Accurate quantitative estimation of energy performance of residential buildings using statistical machine learning tools},
  author  = {Tsanas, Athanasios and Xifara, Angeliki},
  journal = {Energy and Buildings},
  volume  = {49},
  pages   = {560--567},
  year    = {2012},
  publisher = {Elsevier}
}
```

<img width="100%" src="divider.svg" alt="divider" />

## Paper Outline
`Abstract` → `Introduction` → `Related Work` → `Dataset Description` → `Preprocessing and Feature Selection` → `Regression Methodology` → `Experimental Results` → `Comparison with Baselines` → `Discussion` → `Conclusion` → `References`

| | |
|:---|:---|
| **Target venues** | IEEE International Conference on Smart Grid Communications · IEEE International Conference on Sustainable Energy Technologies |
| **Keywords** | `Building energy efficiency` · `Heating load` · `Cooling load` · `Multiple linear regression` |

<img width="100%" src="divider.svg" alt="divider" />

## Project Contributors

<p align="center">
  <img src="shakib.png" width="150" alt="Md. Shakib Hossan" /><br/>
  <b>Md. Shakib Hossan</b><br/>
  <img src="https://img.shields.io/badge/ID-2024--3--60--676-FF5E3A?style=flat-square" alt="ID" /><br/>
  <sub>Team Member</sub>
</p>

<br/>

<p align="center">
  <img src="footer.svg" width="100%" alt="footer" />
</p>
