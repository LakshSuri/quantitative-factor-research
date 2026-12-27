import streamlit as st
from diagnostics_view import diagnostics_view
import plotly.graph_objects as go
from experiments import ROOT,SPEC,study
from dashboard import sidebar,hero,chart,line,metrics,table,COLORS

st.set_page_config(page_title="Quantitative Factor Research",layout="wide")
st.html(ROOT/"static/laboratory.css")

pages = [row[0] for row in SPEC]
page,seed = sidebar(pages)
i = pages.index(page)
_,key,cols,unit,description = SPEC[i]
hero(f"{i+1:02}",page,page if i else "Quantitative Factor Research",description)

@st.cache_data(max_entries=32)
def calculate(i,seed,window,block):
    return study(i,seed,window,block)

window = 60
if i in (3,4):
    window = st.select_slider("Training months",[24,36,60,90,120],value=60)
block = 12
if i == 6:
    block = st.select_slider("Block length",[1,3,6,12,24],value=12)
d = calculate(i,seed,window,block)
metrics({"Rows":len(d),"Seed":seed,"Series":len(cols)})
fig = go.Figure()
for name,color in zip(cols,COLORS):
    x = d.iloc[:,0]
    if i in (1,6):
        fig.add_bar(x=x,y=d[name],name=name,marker_color=color)
    else:
        fig.add_trace(line(x,d[name],name,color))
chart(fig,d.columns[0],unit,"y" if i in (0,2,4,5,7) else "")
table(d,key)
st.caption("Synthetic observations · Educational research")

with st.expander("Recorded baseline · seed 42"):
    st.caption("Fixed settings · 60 training months · 12-month blocks")
    for folder,ext in [("figures","png"),("data","csv")]:
        path = ROOT/f"results/{folder}/{key}.{ext}"
        if ext == "png":
            st.image(str(path),width="stretch")
        st.download_button("Baseline "+ext.upper(),path.read_bytes(),path.name)
    report = ROOT/"research/technical_report.md"
    st.download_button("Technical report",report.read_bytes(),report.name)


if i == 1:
    st.divider()

    if st.checkbox(
        "Show advanced statistical diagnostics",
        key="advanced_diagnostics"
    ):
        diagnostics_view(seed)
