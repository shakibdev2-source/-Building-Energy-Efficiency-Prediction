import glob
import os
import warnings

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
import statsmodels.api as sm
from scipy import stats
from sklearn.dummy import DummyRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LassoCV, LinearRegression, RidgeCV
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import KFold, cross_validate, train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import PolynomialFeatures, StandardScaler
from sklearn.tree import DecisionTreeRegressor
from statsmodels.stats.outliers_influence import variance_inflation_factor

warnings.filterwarnings("ignore")

SEED = 42
VIF_THRESHOLD = 10.0
TARGETS = ["heating_load", "cooling_load"]
NUMERIC = ["relative_compactness", "surface_area", "wall_area", "roof_area", "overall_height",
           "glazing_area"]
PROTECTED = ["relative_compactness", "overall_height", "glazing_area"]
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(BASE_DIR, "results")
os.makedirs(OUT_DIR, exist_ok=True)
np.random.seed(SEED)

RENAME = {"X1": "relative_compactness", "X2": "surface_area", "X3": "wall_area", "X4": "roof_area",
          "X5": "overall_height", "X6": "orientation", "X7": "glazing_area",
          "X8": "glazing_distribution", "Y1": "heating_load", "Y2": "cooling_load"}


def load_data():
    xlsx = glob.glob(os.path.join(BASE_DIR, "ENB2012*.xlsx"))
    csv = glob.glob(os.path.join(BASE_DIR, "ENB2012*.csv"))
    if xlsx:
        df = pd.read_excel(xlsx[0])
    elif csv:
        df = pd.read_csv(csv[0])
    else:
        from ucimlrepo import fetch_ucirepo
        data = fetch_ucirepo(id=242)
        df = pd.concat([data.data.features, data.data.targets], axis=1)
    return df.rename(columns=RENAME)


def build_matrix(df):
    x = df.drop(columns=TARGETS)
    x = pd.get_dummies(x, columns=["orientation", "glazing_distribution"], drop_first=True, dtype=float)
    return x.astype(float)


def save_fig(name):
    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, name), dpi=150)
    plt.close()


def explore(df):
    print("Shape:", df.shape)
    print("Missing values:", int(df.isna().sum().sum()))
    print("Duplicate rows:", int(df.duplicated().sum()))
    print(df[TARGETS].describe().round(2))

    fig, axes = plt.subplots(1, 2, figsize=(11, 4))
    for ax, target, color in zip(axes, TARGETS, ["tab:red", "tab:blue"]):
        df[target].plot.hist(bins=30, ax=ax, color=color)
        ax.set_title(target.replace("_", " ").title() + " distribution")
        ax.set_xlabel("kWh/m2")
    save_fig("target_distributions.png")

    fig, axes = plt.subplots(2, 3, figsize=(15, 8))
    for row, (target, color) in enumerate(zip(TARGETS, ["tab:red", "tab:blue"])):
        for col, feature in enumerate(["relative_compactness", "glazing_area", "overall_height"]):
            ax = axes[row, col]
            ax.scatter(df[feature], df[target], s=10, alpha=0.35, color=color)
            means = df.groupby(feature)[target].mean()
            ax.plot(means.index, means.values, color="black", marker="o", linewidth=1.5)
            ax.set_xlabel(feature.replace("_", " "))
            ax.set_ylabel(target.replace("_", " "))
    fig.suptitle("Energy loads vs. key building characteristics (black: group mean)")
    save_fig("nonlinearity_check.png")

    print("\nMean load by glazing area")
    print(df.groupby("glazing_area")[TARGETS].mean().round(2))
    print("\nMean load by overall height")
    print(df.groupby("overall_height")[TARGETS].mean().round(2))


def vif_table(x):
    xc = sm.add_constant(x, has_constant="add")
    with np.errstate(all="ignore"):
        values = [variance_inflation_factor(xc.values, i) for i in range(1, xc.shape[1])]
    return pd.Series(values, index=x.columns).fillna(np.inf)


def reduce_vif(x):
    columns = list(x.columns)
    removed = []
    while True:
        vif = vif_table(x[columns])
        candidates = vif.drop(labels=[c for c in PROTECTED if c in vif.index])
        if candidates.empty or candidates.max() <= VIF_THRESHOLD:
            break
        worst = candidates.idxmax()
        columns.remove(worst)
        removed.append(worst)
    return columns, removed


def select_features(x_train, y_train):
    data = x_train[NUMERIC].join(y_train)
    corr = data.corr()
    plt.figure(figsize=(9, 7.5))
    sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm", center=0)
    plt.title("Correlation matrix (training data)")
    save_fig("correlation_heatmap.png")
    pairs = [(a, b, round(float(corr.loc[a, b]), 3)) for i, a in enumerate(NUMERIC)
             for b in NUMERIC[i + 1:] if abs(corr.loc[a, b]) > 0.8]
    print("Highly correlated predictor pairs (|r| > 0.8):")
    for pair in pairs:
        print("  ", pair)

    initial_vif = vif_table(x_train)
    columns, removed = reduce_vif(x_train)
    print("\nRemoved by VIF filter:", removed)
    print("Features kept:", columns)

    plot_vif = initial_vif.replace(np.inf, 1e4).sort_values()
    plt.figure(figsize=(8, 6))
    plot_vif.plot.barh(color="tab:purple")
    plt.xscale("log")
    plt.axvline(VIF_THRESHOLD, color="red", linestyle="--", label=f"VIF = {VIF_THRESHOLD:.0f}")
    plt.legend()
    plt.xlabel("VIF (log scale, capped at 10000)")
    plt.title("Initial variance inflation factors")
    save_fig("vif.png")

    scaler = StandardScaler().fit(x_train[columns])
    lasso_table = {}
    for target in TARGETS:
        lasso = LassoCV(cv=5, max_iter=100000, random_state=SEED)
        lasso.fit(scaler.transform(x_train[columns]), y_train[target])
        coef = pd.Series(lasso.coef_, index=columns)
        lasso_table[target + "_lasso_coef"] = coef
        print(f"LASSO ({target}) zeroed:", list(coef[coef == 0].index))

    table = pd.DataFrame({"initial_vif": initial_vif, "kept_after_vif": [c in columns for c in x_train.columns]})
    for target in TARGETS:
        table[target + "_corr"] = x_train.apply(lambda c: np.corrcoef(c, y_train[target])[0, 1]
                                                if c.std() > 0 else 0.0)
    table = table.join(pd.DataFrame(lasso_table))
    table.to_csv(os.path.join(OUT_DIR, "feature_selection.csv"))
    return columns


def add_poly(x):
    numeric = [c for c in NUMERIC if c in x.columns]
    pf = PolynomialFeatures(degree=2, include_bias=False)
    poly = pd.DataFrame(pf.fit_transform(x[numeric]), columns=pf.get_feature_names_out(numeric), index=x.index)
    return pd.concat([poly, x.drop(columns=numeric)], axis=1)


def add_interactions(x):
    x = x.copy()
    for column in [c for c in x.columns if c.startswith("orientation_")]:
        x[f"glazing_area*{column}"] = x["glazing_area"] * x[column]
    return x


def metrics(y_true, pred, p):
    n = len(y_true)
    r2 = r2_score(y_true, pred)
    adj = 1 - (1 - r2) * (n - 1) / (n - p - 1) if n - p - 1 > 0 else np.nan
    return {"RMSE": float(np.sqrt(mean_squared_error(y_true, pred))),
            "MAE": float(mean_absolute_error(y_true, pred)), "R2": float(r2), "Adj_R2": float(adj)}


def cv_summary(model, x, y):
    scoring = {"rmse": "neg_root_mean_squared_error", "mae": "neg_mean_absolute_error", "r2": "r2"}
    scores = cross_validate(model, x, y, cv=KFold(10, shuffle=True, random_state=SEED), scoring=scoring)
    return {"RMSE": f"{-scores['test_rmse'].mean():.3f} +/- {scores['test_rmse'].std():.3f}",
            "MAE": f"{-scores['test_mae'].mean():.3f} +/- {scores['test_mae'].std():.3f}",
            "R2": f"{scores['test_r2'].mean():.4f} +/- {scores['test_r2'].std():.4f}"}


def make_specs(features):
    alphas = np.logspace(-3, 3, 25)

    def base(x):
        return x[features]

    def single(x):
        return x[["relative_compactness"]]

    def poly(x):
        return add_poly(x[features])

    def inter(x):
        return add_interactions(x[features])

    def full(x):
        return add_interactions(add_poly(x[features]))

    return [
        ("Mean baseline", DummyRegressor(strategy="mean"), base),
        ("Single variable (compactness)", LinearRegression(), single),
        ("OLS", LinearRegression(), base),
        ("Ridge", make_pipeline(StandardScaler(), RidgeCV(alphas=alphas, cv=5)), base),
        ("LASSO", make_pipeline(StandardScaler(), LassoCV(cv=5, max_iter=100000, random_state=SEED)), base),
        ("OLS + polynomial", LinearRegression(), poly),
        ("OLS + interactions", LinearRegression(), inter),
        ("OLS + poly + interactions", LinearRegression(), full),
        ("Ridge + poly + interactions", make_pipeline(StandardScaler(), RidgeCV(alphas=alphas, cv=5)), full),
        ("Decision Tree", DecisionTreeRegressor(min_samples_leaf=3, random_state=SEED), base),
        ("Random Forest", RandomForestRegressor(n_estimators=300, random_state=SEED, n_jobs=-1), base),
    ]


def markdown_table(df):
    header = "| " + " | ".join(df.index.names + list(df.columns)) + " |"
    divider = "|" + ":---|" * (len(df.index.names) + len(df.columns))
    rows = []
    for index, row in df.iterrows():
        index = index if isinstance(index, tuple) else (index,)
        rows.append("| " + " | ".join(list(map(str, index)) + [str(v) for v in row]) + " |")
    return "\n".join([header, divider] + rows)


def main():
    df = load_data()
    explore(df)
    x_all = build_matrix(df)
    y_all = df[TARGETS]

    x_train, x_test, y_train, y_test = train_test_split(x_all, y_all, test_size=0.2, random_state=SEED)
    print(f"\nTrain/test split (80:20): {len(x_train)} / {len(x_test)} buildings")
    features = select_features(x_train, y_train)

    test_rows, cv_rows, fitted, predictions = {}, {}, {}, {}
    for target in TARGETS:
        for name, model, transform in make_specs(features):
            xtr, xte = transform(x_train), transform(x_test)
            model.fit(xtr, y_train[target])
            pred = model.predict(xte)
            p = 0 if name == "Mean baseline" else xte.shape[1]
            test_rows[(target, name)] = metrics(y_test[target], pred, p)
            cv_rows[(target, name)] = cv_summary(model, xtr, y_train[target])
            fitted[(target, name)], predictions[(target, name)] = model, pred
        print(f"done: {target}")

    test_table = pd.DataFrame(test_rows).T.round(4)
    test_table.index.names = ["Target", "Model"]
    cv_table = pd.DataFrame(cv_rows).T
    cv_table.index.names = ["Target", "Model"]
    test_table.to_csv(os.path.join(OUT_DIR, "test_results.csv"))
    cv_table.to_csv(os.path.join(OUT_DIR, "cv_results.csv"))
    pd.set_option("display.width", 220)
    pd.set_option("display.max_columns", 20)
    pd.set_option("display.max_rows", 100)
    print("\nTest set results (20% hold-out)")
    print(test_table)
    print("\n10-fold cross-validation (training set)")
    print(cv_table)

    joint_models = {
        "Ridge": make_pipeline(StandardScaler(), RidgeCV(alphas=np.logspace(-3, 3, 25), cv=5)),
        "Decision Tree": DecisionTreeRegressor(min_samples_leaf=3, random_state=SEED),
        "Random Forest": RandomForestRegressor(n_estimators=300, random_state=SEED, n_jobs=-1),
    }
    joint_rows = {}
    for name, model in joint_models.items():
        model.fit(x_train[features], y_train)
        pred = model.predict(x_test[features])
        for i, target in enumerate(TARGETS):
            joint = metrics(y_test[target], pred[:, i], len(features))
            separate = test_rows[(target, name)]
            joint_rows[(name, target)] = {"RMSE separate": round(separate["RMSE"], 4),
                                          "RMSE joint": round(joint["RMSE"], 4),
                                          "R2 separate": round(separate["R2"], 4),
                                          "R2 joint": round(joint["R2"], 4)}
    joint_table = pd.DataFrame(joint_rows).T
    joint_table.index.names = ["Model", "Target"]
    joint_table.to_csv(os.path.join(OUT_DIR, "multioutput_comparison.csv"))
    print("\nSeparate models vs. multi-output (joint) models, test set")
    print(joint_table)

    with open(os.path.join(OUT_DIR, "results_tables.md"), "w") as handle:
        handle.write("### Held-out test set (20%)\n\n" + markdown_table(test_table.round(3)) + "\n\n")
        handle.write("### 10-fold cross-validation\n\n" + markdown_table(cv_table) + "\n\n")
        handle.write("### Separate vs. multi-output models\n\n" + markdown_table(joint_table) + "\n")

    fig, axes = plt.subplots(1, 2, figsize=(14, 6))
    for ax, target, color in zip(axes, TARGETS, ["tab:red", "tab:blue"]):
        values = test_table.loc[target, "RMSE"].sort_values(ascending=False)
        values.plot.barh(ax=ax, color=color)
        ax.set_title(target.replace("_", " ").title() + ": test RMSE")
        ax.set_xlabel("RMSE (kWh/m2)")
        ax.set_ylabel("")
    save_fig("model_comparison.png")

    fig, axes = plt.subplots(2, 2, figsize=(10, 9))
    for row, target in enumerate(TARGETS):
        for col, name in enumerate(["OLS + poly + interactions", "Random Forest"]):
            ax = axes[row, col]
            ax.scatter(y_test[target], predictions[(target, name)], s=14, alpha=0.6)
            low, high = y_test[target].min(), y_test[target].max()
            ax.plot([low, high], [low, high], "r--")
            ax.set_xlabel("Actual")
            ax.set_ylabel("Predicted")
            ax.set_title(f"{target.replace('_', ' ').title()}: {name}")
    save_fig("predicted_vs_actual.png")

    z_train = (x_train[features] - x_train[features].mean()) / x_train[features].std().replace(0, 1)
    fig, axes = plt.subplots(1, 2, figsize=(15, 6))
    for ax, target in zip(axes, TARGETS):
        ols = sm.OLS(y_train[target], sm.add_constant(x_train[features], has_constant="add")).fit()
        ols_z = sm.OLS(y_train[target], sm.add_constant(z_train, has_constant="add")).fit()
        ci = ols.conf_int()
        coefficients = pd.DataFrame({"coefficient": ols.params, "std_error": ols.bse, "p_value": ols.pvalues,
                                     "ci_lower": ci[0], "ci_upper": ci[1], "std_coefficient": ols_z.params})
        coefficients.to_csv(os.path.join(OUT_DIR, f"coefficients_{target.split('_')[0]}.csv"))
        print(f"\nOLS inference ({target}, training set)")
        print(f"F-statistic = {ols.fvalue:.2f}, p-value = {ols.f_pvalue:.4g}")
        print(f"R-squared = {ols.rsquared:.4f}, adjusted R-squared = {ols.rsquared_adj:.4f}")
        print(coefficients.drop(index="const").reindex(
            coefficients.drop(index="const")["std_coefficient"].abs().sort_values(ascending=False).index
        ).head(6).round(4))
        zci = ols_z.conf_int().drop(index="const")
        zcoef = ols_z.params.drop(index="const").sort_values()
        ax.barh(zcoef.index, zcoef.values,
                xerr=[zcoef.values - zci.loc[zcoef.index, 0], zci.loc[zcoef.index, 1] - zcoef.values],
                color=["tab:green" if v < 0 else "tab:red" for v in zcoef.values], capsize=3)
        ax.axvline(0, color="black", linewidth=0.8)
        ax.set_title(target.replace("_", " ").title() + ": standardized OLS coefficients (95% CI)")
        ax.set_xlabel("kWh/m2 per 1 SD")
    save_fig("coefficients.png")

    fig, axes = plt.subplots(2, 3, figsize=(16, 9))
    for row, target in enumerate(TARGETS):
        fitted_values = predictions[(target, "OLS")]
        residuals = y_test[target].values - fitted_values
        axes[row, 0].scatter(fitted_values, residuals, s=14, alpha=0.6)
        axes[row, 0].axhline(0, color="red")
        axes[row, 0].set_xlabel("Fitted values")
        axes[row, 0].set_ylabel("Residuals")
        axes[row, 0].set_title(target.replace("_", " ").title() + ": residuals vs. fitted")
        axes[row, 1].hist(residuals, bins=25, color="tab:blue")
        axes[row, 1].set_title("Residual distribution")
        stats.probplot(residuals, dist="norm", plot=axes[row, 2])
        axes[row, 2].set_title("Normal Q-Q plot")
        print(f"OLS test residuals ({target}): mean = {residuals.mean():.3f}, std = {residuals.std():.3f}, "
              f"skewness = {stats.skew(residuals):.3f}")
    save_fig("residual_analysis.png")

    print(f"\nAll tables and figures saved in: {OUT_DIR}")


if __name__ == "__main__":
    main()
