# Diagnose: "How do discounts affect profit?"
import streamlit as st
from utils import load_data

df = load_data()
latest = int(df['order_year'].max())
year_df = df[df['order_year'] == latest].copy()

st.title('How do discounts affect profit?')
st.caption(f'Superstore orders, {latest}.')

year_df['discounted'] = year_df['discount'] > 0
discounted = year_df[year_df['discounted']]
full_price = year_df[~year_df['discounted']]

discount_share = discounted['sales'].sum() / year_df['sales'].sum()
discount_margin = discounted['profit'].sum() / discounted['sales'].sum()
full_margin = full_price['profit'].sum() / full_price['sales'].sum()
margin_gap = discount_margin - full_margin
loss_lines = int((year_df['profit'] < 0).sum())

c1, c2, c3 = st.columns(3)
c1.metric('Sales at a discount', f'{discount_share:.1%}', border=True)
c2.metric('Discounted-line margin', f'{discount_margin:.1%}',
          f'{margin_gap:+.1%} vs full-price',
          border=True)
c3.metric('Loss-making order lines', f'{loss_lines:,}', border=True)
