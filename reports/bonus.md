## Daytime association
| night_buyer   |   users |     pre |    post |   conversion |        cm |
|:--------------|--------:|--------:|--------:|-------------:|----------:|
| False         |   33032 | 3.39913 | 3.43730 |      0.86619 | 334.10210 |
| True          |    8968 | 3.45395 | 3.43912 |      0.86307 | 333.88194 |

Compare all assigned users by eventual night purchase. Pre and post are daytime orders per user in equal windows. Post-launch means are similar. Self-selection and different prior activity limit causal interpretation.

## Four weeks of night demand
Rolling one-week forecasts for weeks 5 through 8 use only earlier weeks. Last-week weekday copy scored MAE 18.64, RMSE 24.96 daily orders. A three-week same-weekday mean scored 20.18 and 24.43. Repeat the lower MAE profile with unchanged pricing and coverage. The empirical prediction band uses the largest absolute weekly validation error. Four errors cannot establish reliable coverage or capture policy changes.

|     week |     orders |        low |       high |
|---------:|-----------:|-----------:|-----------:|
|  9.00000 | 3538.00000 | 3439.00000 | 3637.00000 |
| 10.00000 | 3538.00000 | 3439.00000 | 3637.00000 |
| 11.00000 | 3538.00000 | 3439.00000 | 3637.00000 |
| 12.00000 | 3538.00000 | 3439.00000 | 3637.00000 |