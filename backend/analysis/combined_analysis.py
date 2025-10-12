import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

def correlate_covid_nba(covid_df, nba_df, team_name):
    covid_daily = covid_df.groupby('Date')['Cases'].sum().diff().fillna(0)
    covid_daily = covid_daily.reset_index()
    merged = pd.merge_asof(nba_df.sort_values('GAME_DATE'),
                           covid_daily.rename(columns={'Date': 'GAME_DATE', 'Cases': 'Daily_Cases'}),
                           on='GAME_DATE')
    corr = merged['PTS'].corr(merged['Daily_Cases'])
    plt.figure(figsize=(6,4))
    sns.scatterplot(x='Daily_Cases', y='PTS', data=merged)
    plt.title(f"{team_name}: COVID Cases vs Points (corr={corr:.2f})")
    plot_path = os.path.join("static/plots", f"{team_name}_correlation.png")
    plt.savefig(plot_path)
    plt.close()
    return {"correlation": round(corr, 2)}, plot_path
