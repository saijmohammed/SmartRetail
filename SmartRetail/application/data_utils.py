"""Validation de l'export du notebook Forecasting, sans dépendance à Streamlit."""
import pandas as pd


def load_predictions(file):
    df = pd.read_csv(file)
    required = ['date', 'store_nbr', 'family', 'ventes_predites', 'horizon_jours']
    missing = set(required).difference(df.columns)
    if missing:
        raise ValueError('Colonnes manquantes : ' + ', '.join(sorted(missing)))
    df = df[required].copy()
    df['date'] = pd.to_datetime(df['date'], errors='raise')
    df['ventes_predites'] = pd.to_numeric(df['ventes_predites'], errors='raise')
    df['store_nbr'] = pd.to_numeric(df['store_nbr'], errors='raise')
    df['horizon_jours'] = pd.to_numeric(df['horizon_jours'], errors='raise')
    if df.isna().any().any() or df.empty:
        raise ValueError('Export vide ou valeurs manquantes.')
    if not df['ventes_predites'].map(lambda v: abs(v) < float('inf')).all():
        raise ValueError('Prévisions non finies.')
    if not df['store_nbr'].between(1,54).all() or not df['horizon_jours'].between(1,7).all():
        raise ValueError('Magasins ou horizons invalides.')
    if df.duplicated(['date','store_nbr','family']).any():
        raise ValueError('Plusieurs prévisions pour une même clé date/magasin/famille. Exportez un seul RUN_ID.')
    return df
