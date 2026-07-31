import streamlit as st
import plotly.graph_objects as go

from maxima_minima import (
    find_maxima_minima,
    evaluate_function,
    create_x_values
)


st.set_page_config(
    page_title="Maxima & Minima Finder",
    page_icon="📈"
)


st.title("📈 Maxima & Minima Finder")

st.write(
    "Numerical Differentiation using Finite Difference Method"
)


function = st.sidebar.text_input(
    "Function f(x)",
    "x**3 - 3*x + 1"
)


start = st.sidebar.number_input(
    "Start value",
    value=-2.0
)


end = st.sidebar.number_input(
    "End value",
    value=2.0
)


step = st.sidebar.number_input(
    "Step size",
    value=0.5
)



if st.sidebar.button("Find Maxima & Minima"):


    table, maxima, minima = find_maxima_minima(
        function,
        start,
        end,
        step
    )


    st.subheader("Difference Table")

    st.table(table)



    st.subheader("Results")


    if maxima:

        st.success("Local Maximum")

        for x,y in maxima:
            st.write(
                f"x = {x}, f(x) = {y}"
            )


    if minima:

        st.info("Local Minimum")

        for x,y in minima:
            st.write(
                f"x = {x}, f(x) = {y}"
            )



    x_values = create_x_values(
        start,
        end,
        step
    )


    y_values = evaluate_function(
        function,
        x_values
    )



    fig = go.Figure()



    fig.add_trace(
        go.Scatter(
            x=x_values,
            y=y_values,
            mode="lines",
            name="f(x)"
        )
    )



    if maxima:

        fig.add_trace(
            go.Scatter(
                x=[p[0] for p in maxima],
                y=[p[1] for p in maxima],
                mode="markers",
                name="Maximum",
                marker=dict(size=12)
            )
        )



    if minima:

        fig.add_trace(
            go.Scatter(
                x=[p[0] for p in minima],
                y=[p[1] for p in minima],
                mode="markers",
                name="Minimum",
                marker=dict(size=12)
            )
        )


    fig.update_layout(
        title="Function Graph",
        xaxis_title="x",
        yaxis_title="f(x)"
    )


    st.plotly_chart(fig)