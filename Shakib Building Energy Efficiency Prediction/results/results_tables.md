### Held-out test set (20%)

| Target | Model | RMSE | MAE | R2 | Adj_R2 |
|:---|:---|:---|:---|:---|:---|
| heating_load | Mean baseline | 10.238 | 9.272 | -0.006 | -0.006 |
| heating_load | Single variable (compactness) | 8.23 | 6.552 | 0.35 | 0.346 |
| heating_load | OLS | 2.942 | 2.197 | 0.917 | 0.91 |
| heating_load | Ridge | 2.945 | 2.196 | 0.917 | 0.91 |
| heating_load | LASSO | 2.953 | 2.196 | 0.916 | 0.909 |
| heating_load | OLS + polynomial | 2.6 | 1.794 | 0.935 | 0.924 |
| heating_load | OLS + interactions | 2.949 | 2.202 | 0.917 | 0.908 |
| heating_load | OLS + poly + interactions | 2.6 | 1.793 | 0.935 | 0.922 |
| heating_load | Ridge + poly + interactions | 2.033 | 1.5 | 0.96 | 0.953 |
| heating_load | Decision Tree | 0.486 | 0.338 | 0.998 | 0.998 |
| heating_load | Random Forest | 0.526 | 0.358 | 0.997 | 0.997 |
| cooling_load | Mean baseline | 9.666 | 8.742 | -0.008 | -0.008 |
| cooling_load | Single variable (compactness) | 7.703 | 6.265 | 0.36 | 0.355 |
| cooling_load | OLS | 3.156 | 2.229 | 0.892 | 0.883 |
| cooling_load | Ridge | 3.164 | 2.236 | 0.892 | 0.883 |
| cooling_load | LASSO | 3.167 | 2.234 | 0.892 | 0.882 |
| cooling_load | OLS + polynomial | 2.876 | 2.062 | 0.911 | 0.896 |
| cooling_load | OLS + interactions | 3.155 | 2.227 | 0.892 | 0.881 |
| cooling_load | OLS + poly + interactions | 2.883 | 2.058 | 0.91 | 0.893 |
| cooling_load | Ridge + poly + interactions | 2.522 | 1.781 | 0.931 | 0.918 |
| cooling_load | Decision Tree | 2.134 | 1.317 | 0.951 | 0.947 |
| cooling_load | Random Forest | 2.043 | 1.269 | 0.955 | 0.951 |

### 10-fold cross-validation

| Target | Model | RMSE | MAE | R2 |
|:---|:---|:---|:---|:---|
| heating_load | Mean baseline | 10.053 +/- 0.408 | 9.116 +/- 0.409 | -0.0181 +/- 0.0194 |
| heating_load | Single variable (compactness) | 7.810 +/- 0.498 | 6.001 +/- 0.400 | 0.3846 +/- 0.0533 |
| heating_load | OLS | 2.875 +/- 0.165 | 2.145 +/- 0.134 | 0.9162 +/- 0.0108 |
| heating_load | Ridge | 2.873 +/- 0.163 | 2.142 +/- 0.132 | 0.9163 +/- 0.0106 |
| heating_load | LASSO | 2.874 +/- 0.165 | 2.137 +/- 0.132 | 0.9163 +/- 0.0105 |
| heating_load | OLS + polynomial | 2.536 +/- 0.145 | 1.843 +/- 0.120 | 0.9346 +/- 0.0092 |
| heating_load | OLS + interactions | 2.891 +/- 0.161 | 2.158 +/- 0.134 | 0.9153 +/- 0.0103 |
| heating_load | OLS + poly + interactions | 2.551 +/- 0.142 | 1.853 +/- 0.121 | 0.9339 +/- 0.0089 |
| heating_load | Ridge + poly + interactions | 2.098 +/- 0.157 | 1.599 +/- 0.105 | 0.9551 +/- 0.0081 |
| heating_load | Decision Tree | 0.609 +/- 0.066 | 0.395 +/- 0.040 | 0.9962 +/- 0.0009 |
| heating_load | Random Forest | 0.503 +/- 0.038 | 0.337 +/- 0.025 | 0.9974 +/- 0.0004 |
| cooling_load | Mean baseline | 9.464 +/- 0.611 | 8.543 +/- 0.601 | -0.0179 +/- 0.0170 |
| cooling_load | Single variable (compactness) | 7.246 +/- 0.696 | 5.618 +/- 0.540 | 0.4029 +/- 0.0628 |
| cooling_load | OLS | 3.291 +/- 0.329 | 2.380 +/- 0.178 | 0.8762 +/- 0.0193 |
| cooling_load | Ridge | 3.287 +/- 0.339 | 2.380 +/- 0.179 | 0.8765 +/- 0.0198 |
| cooling_load | LASSO | 3.285 +/- 0.345 | 2.378 +/- 0.181 | 0.8766 +/- 0.0202 |
| cooling_load | OLS + polynomial | 2.981 +/- 0.301 | 2.179 +/- 0.165 | 0.8983 +/- 0.0162 |
| cooling_load | OLS + interactions | 3.308 +/- 0.327 | 2.395 +/- 0.182 | 0.8750 +/- 0.0190 |
| cooling_load | OLS + poly + interactions | 2.996 +/- 0.293 | 2.190 +/- 0.170 | 0.8973 +/- 0.0155 |
| cooling_load | Ridge + poly + interactions | 2.666 +/- 0.226 | 1.919 +/- 0.140 | 0.9188 +/- 0.0100 |
| cooling_load | Decision Tree | 2.055 +/- 0.273 | 1.234 +/- 0.193 | 0.9515 +/- 0.0108 |
| cooling_load | Random Forest | 1.760 +/- 0.288 | 1.091 +/- 0.183 | 0.9642 +/- 0.0100 |

### Separate vs. multi-output models

| Model | Target | RMSE separate | RMSE joint | R2 separate | R2 joint |
|:---|:---|:---|:---|:---|:---|
| Ridge | heating_load | 2.9453 | 2.9453 | 0.9168 | 0.9168 |
| Ridge | cooling_load | 3.164 | 3.1604 | 0.892 | 0.8922 |
| Decision Tree | heating_load | 0.4855 | 0.4864 | 0.9977 | 0.9977 |
| Decision Tree | cooling_load | 2.1343 | 2.1845 | 0.9508 | 0.9485 |
| Random Forest | heating_load | 0.5264 | 0.5131 | 0.9973 | 0.9975 |
| Random Forest | cooling_load | 2.0432 | 2.163 | 0.9549 | 0.9495 |
