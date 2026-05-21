"""Dashboard - Gera visualizações dos dados coletados"""
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

def generate_dashboard():
    """Gera dashboard a partir dos dados coletados"""
    data_file = Path('scraped_data.csv')
    
    if not data_file.exists():
        print("❌ Execute scraper.py primeiro!")
        return
    
    df = pd.read_csv(data_file)
    
    # Configurações do gráfico
    sns.set_theme(style="whitegrid")
    fig, axes = plt.subplots(1, 2, figsize=(16, 6))
    
    # Gráfico 1: Distribuição
    axes[0].set_title('Distribuição de Dados')
    df.plot(kind='bar', ax=axes[0])
    
    # Gráfico 2: Timeline
    axes[1].set_title('Timeline de Coleta')
    df['scraped_at'] = pd.to_datetime(df['scraped_at'])
    df.set_index('scraped_at').resample('h').count().plot(ax=axes[1])
    
    plt.tight_layout()
    plt.savefig('dashboard.png', dpi=150)
    print("✓ Dashboard gerado: dashboard.png")

if __name__ == "__main__":
    generate_dashboard()
