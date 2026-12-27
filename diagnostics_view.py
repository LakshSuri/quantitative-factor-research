"""Interactive statistical diagnostics."""

import streamlit as st
import plotly.graph_objects as go

from panel import panel, F
from inference import analyze


def diagnostics_view(seed):
    st.subheader("Model diagnostics")

    lag = st.slider(
        "Maximum lag in months",
        1,24,6
    )

    split = st.slider(
        "First month of second period",
        25,217,121
    )

    a = analyze(panel(seed),lag,split-1)

    st.caption(
        "Approximate two-sided tests against zero. "
        "The simulated break limits interpretation."
    )

    st.dataframe(
        a["inference"],
        hide_index=True
    )

    st.caption(
        "HAC is the Newey–West standard error. "
        "Low and High give approximate 95% limits."
    )

    z = a["correlation"][F].to_numpy()

    fig = go.Figure(
        go.Heatmap(
            x=F,
            y=F,
            z=z,
            zmin=-1,
            zmax=1,
            colorscale=[
                "#D36B40",
                "#F1EFE7",
                "#087F75"
            ],
            texttemplate="%{z:.2f}"
        )
    )

    fig.update_layout(
        title="Factor correlations",
        height=390
    )

    st.plotly_chart(fig)

    st.dataframe(
        a["vif"],
        hide_index=True
    )

    st.caption(
        "A variance inflation factor near one indicates "
        "little linear overlap."
    )

    st.subheader("Residual dependence")

    st.bar_chart(
        a["serial"],
        x="Lag",
        y="ACF"
    )

    st.dataframe(
        a["serial"],
        hide_index=True
    )

    st.caption(
        "Q is the cumulative Ljung–Box statistic. "
        "P is an approximate reference probability."
    )

    r = a["breaks"]

    best = int(
        r.loc[
            r.RSSReduction.idxmax(),
            "FirstMonth"
        ]
    )

    st.subheader("Exposure shift")

    st.write(
        f"Best fit at month {best} · "
        "Simulated change at month 121"
    )

    fig = go.Figure(
        go.Scatter(
            x=r.FirstMonth,
            y=r.RSSReduction,
            mode="lines"
        )
    )

    fig.add_vline(
        x=121,
        line_dash="dot",
        line_color="#FF925F"
    )

    fig.add_vline(
        x=split,
        line_dash="dash",
        line_color="#087F75"
    )

    fig.update_layout(
        xaxis_title="First month of second period",
        yaxis_title="Reduction in residual sum of squares",
        yaxis_tickformat=".0%"
    )

    st.plotly_chart(fig)

    st.caption(
        "Before and After show market slopes for the "
        "selected split. All coefficients are refitted."
    )

    st.dataframe(
        a["chosen"],
        hide_index=True
    )

    for key,frame in a.items():
        st.download_button(
            "Download "+key,
            frame.to_csv(index=False),
            f"{key}.csv",
            "text/csv",
            key="diag_"+key
        )
