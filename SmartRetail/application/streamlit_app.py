import streamlit as st
from data_utils import load_predictions

st.set_page_config(page_title='Smart Retail | Prévisions', layout='wide')
st.title('Smart Retail Intelligence')
st.caption('Analyse des prévisions historiques Favorita — modèle exporté depuis Fabric')
source = st.file_uploader('Importer le CSV gold_favorita_future_predictions', type=['csv'])
if source is None:
    st.info('Importez votre export réel du notebook 07. Aucune donnée fictive n’est affichée dans cette application.')
    st.stop()
try:
    df = load_predictions(source)
except Exception as exc:
    st.error(f'Export invalide : {exc}')
    st.stop()
stores = sorted(df.store_nbr.unique().tolist())
families = sorted(df.family.unique().tolist())
a, b = st.columns(2)
selected_stores = a.multiselect('Magasins', stores, default=stores)
selected_families = b.multiselect('Familles de produits', families, default=families)
view = df[df.store_nbr.isin(selected_stores) & df.family.isin(selected_families)]
if view.empty:
    st.warning('Aucune ligne ne correspond aux filtres.')
    st.stop()
st.caption(f"Période : {view.date.min():%d/%m/%Y} – {view.date.max():%d/%m/%Y} | Quantités nettes, pas des montants monétaires ni des stocks à commander.")
a, b, c, d = st.columns(4)
a.metric('Quantités nettes prévues', f'{view.ventes_predites.sum():,.0f}')
b.metric('Magasins', view.store_nbr.nunique())
c.metric('Familles', view.family.nunique())
d.metric('Prévisions', len(view))
st.subheader('Prévisions par jour')
st.line_chart(view.groupby('date').ventes_predites.sum())
st.subheader('Prévisions par famille')
st.bar_chart(view.groupby('family').ventes_predites.sum().sort_values(ascending=False))
st.subheader('Détail des prévisions')
st.dataframe(view.sort_values(['date','store_nbr','family']), use_container_width=True, hide_index=True)
st.download_button('Exporter la sélection', view.to_csv(index=False).encode('utf-8'), 'smartretail_selection.csv', 'text/csv')
