"""Shared dashboard components."""


from pathlib import Path

import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st


ROOT = Path(__file__).resolve().parent

REPOSITORY = (
    "https://github.com/LakshSuri/quantitative-factor-research"
)

PORTFOLIO = (
    "https://lakshsuri.github.io/coding-journey/#projects"
)

REPORT = (
    REPOSITORY + "/blob/main/research/technical_report.md"
)

TEAL = "#A5D5BD"
GOLD = "#FF925F"
BLUE = "#99BCE8"

COLORS = [
    TEAL,
    GOLD,
    BLUE,
    "#C8B2FF",
    "#F0C477",
]

def sidebar(PAGES):
    with st.sidebar:
        logo = (
            ROOT / "assets" / "logo.svg"
        ).read_text(encoding="utf-8")

        logo = logo.replace(
            'width="512" height="512"',
            'width="40" height="40"'
        )

        logo = " ".join(
            line.strip() for line in logo.splitlines()
        )

        st.markdown(
            f"""
            <div style="display:flex;align-items:center;gap:12px;">
                {logo}
                <div>
                    <div class="laboratory-wordmark">
                        FACTOR LAB
                    </div>
                    <div class="laboratory-subtitle">
                        Computational Research
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.divider()

        page = st.radio(
            "Research workspace",
            PAGES
        )

        st.divider()
        st.caption("RESOURCES")

        st.markdown(
            f"[Coding Journey — Portfolio Hub]({PORTFOLIO})"
        )

        st.markdown(
            f"[GitHub Repository]({REPOSITORY})"
        )

        st.markdown(
            f"[Technical Report]({REPORT})"
        )

        st.markdown(
            f"[Release History]({REPOSITORY}/releases)"
        )

        st.divider()

        st.caption("Laksh Suri · Established 2026")

        st.divider()
        st.caption("SYNTHETIC PANEL")

        seed = st.number_input(
            "Random seed",
            0, 999999, 42
        )

    return page, seed


def hero(number, page, title, description):
    st.caption(
        f"QUANTITATIVE FACTOR RESEARCH / "
        f"{number} / {page.upper()}"
    )

    st.title(title)
    st.markdown(description)
    st.divider()


def table(df, name):
    st.dataframe(
        df,
        width="stretch",
        hide_index=True
    )

    st.download_button(
        "Download CSV",
        df.to_csv(index=False).encode(),
        name + ".csv",
        "text/csv",
        key=name,
    )


def chart(fig, x, y, percent=""):
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#191A17",
        plot_bgcolor="#191A17",
        font={
            "family": "Arial, sans-serif",
            "size": 12,
            "color": "#F1EFE7",
        },
        margin={
            "l": 55,
            "r": 25,
            "t": 35,
            "b": 50,
        },
        height=400,
        hovermode="closest",
        legend={
            "orientation": "h",
            "y": 1.08,
            "x": 0,
        },
        xaxis_title=x,
        yaxis_title=y,
    )

    fig.update_xaxes(
        gridcolor="#44473D",
        linecolor="#44473D",
        zerolinecolor="#44473D"
    )

    fig.update_yaxes(
        gridcolor="#44473D",
        linecolor="#44473D",
        zerolinecolor="#44473D"
    )

    if "x" in percent:
        fig.update_xaxes(tickformat=".1%")

    if "y" in percent:
        fig.update_yaxes(tickformat=".1%")

    st.plotly_chart(
        fig,
        width="stretch",
        theme=None,
        config={
            "displaylogo": False,
            "scrollZoom": False,
        }
    )


def metrics(items):
    for col, (label, value) in zip(
        st.columns(len(items)),
        items.items()
    ):
        col.metric(label, value)


def line(x, y, name, color=TEAL, **kwargs):
    return go.Scatter(
        x=x,
        y=y,
        name=name,
        line={
            "color": color,
            "width": 3
        },
        **kwargs
    )
