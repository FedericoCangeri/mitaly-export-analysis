import pandas as pd
import matplotlib.pyplot as plt
from adjustText import adjust_text
from pathlib import Path

_ROOT = Path(__file__).parent.parent
_CLEAN = _ROOT / 'data' / 'processed' / 'export_clean.csv'
_METRICS = _ROOT / 'data' / 'processed' / 'opportunity_metrics.csv'
_VISUAL = _ROOT / 'visuals' / 'opportunity_matrix.png'

def calculate_opportunity_metrics():
    _METRICS.parent.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(_CLEAN)

    df_by_country = df.groupby(['partner', 'year'])['value'].sum().reset_index()

    avg_value = df_by_country.groupby('partner')['value'].mean().reset_index()
    avg_value.columns = ['partner', 'avg_export_value']
    avg_value['avg_export_value'] = avg_value['avg_export_value'] / 1_000_000

    first_year = df_by_country['year'].min()
    last_year = df_by_country['year'].max()
    n_years = last_year - first_year
    pivot = df_by_country.pivot(index='partner', columns='year', values='value')

    growth = ((pivot[last_year] / pivot[first_year]) ** (1 / n_years) - 1) * 100
    growth = growth.reset_index()
    growth.columns = ['partner', 'cagr_growth']

    result = avg_value.merge(growth, on='partner')
    result = result.dropna()
    result.to_csv(_METRICS, index=False)
    print(f"Metriche calcolate per {result.shape[0]} paesi")
    return result

def plot_opportunity_matrix():
    _VISUAL.parent.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(_METRICS)

    df = df[df['partner'].str.match(r'^[A-Z]{2}$')]

    excluded = ['RU']
    df_excluded = df[df['partner'].isin(excluded)]
    df = df[~df['partner'].isin(excluded)]

    df_top = df.sort_values('avg_export_value', ascending=False).head(15)

    median_value = df_top['avg_export_value'].median()
    median_growth = df_top['cagr_growth'].median()

    fig, ax = plt.subplots(figsize=(13, 9))
    fig.patch.set_facecolor('white')

    x_range = df_top['avg_export_value'].max() - df_top['avg_export_value'].min()
    xmax = df_top['avg_export_value'].max() + x_range * 0.15

    y_range = df_top['cagr_growth'].max() - df_top['cagr_growth'].min()
    ymin = df_top['cagr_growth'].min() - y_range * 0.1
    ymax = df_top['cagr_growth'].max() + y_range * 0.1

    ax.axvspan(median_value, xmax, ymin=(median_growth - ymin) / (ymax - ymin), ymax=1,
               color='#2d6a4f', alpha=0.08)
    ax.axvspan(0, median_value, ymin=(median_growth - ymin) / (ymax - ymin), ymax=1,
               color='#a8a8a8', alpha=0.06)

    ax.scatter(df_top['avg_export_value'], df_top['cagr_growth'],
               s=180, alpha=0.85, color='#1f6feb', edgecolors='white', linewidths=1.5, zorder=3)

    ax.axhline(median_growth, color='#888888', linestyle='--', linewidth=1, zorder=1)
    ax.axvline(median_value, color='#888888', linestyle='--', linewidth=1, zorder=1)

    texts = []
    for _, row in df_top.iterrows():
        texts.append(ax.text(row['avg_export_value'], row['cagr_growth'], row['partner'],
                              fontsize=10, fontweight='bold', color='#1a1a1a'))

    adjust_text(texts, ax=ax, expand=(1.4, 1.6), arrowprops=dict(arrowstyle='-', color='#999999', lw=0.6))

    ax.text(xmax * 0.98, ymax * 0.95, 'Mercati prioritari', ha='right',
            fontsize=10, style='italic', color='#2d6a4f', fontweight='bold')
    ax.text(median_value * 0.4, ymax * 0.95, 'Mercati emergenti', ha='center',
            fontsize=10, style='italic', color='#666666')

    ax.set_xlabel('Valore medio export (miliardi EUR)', fontsize=11)
    ax.set_ylabel('Crescita annua composta (%)', fontsize=11)
    ax.set_title('Opportunity Matrix: mercati export Made in Italy', fontsize=14, fontweight='bold', pad=15)

    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.set_xlim(0, xmax)
    ax.set_ylim(ymin, ymax)

    plt.tight_layout()
    plt.savefig(_VISUAL, dpi=150, facecolor='white')
    print(f"Grafico salvato in {_VISUAL}")
    if not df_excluded.empty:
        print(f"Nota: esclusi dal grafico per outlier estremo: {df_excluded['partner'].tolist()}")
    plt.show()

if __name__ == "__main__":
    calculate_opportunity_metrics()
    plot_opportunity_matrix()
