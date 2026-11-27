from dash import Dash, html, Input, Output, dcc
import plotly.express as px

df = px.data.iris()
app = Dash(__name__)

app.layout = html.Div([
    html.H1("Iris flower analysis dashboard"),
    html.Label("Select flower species"),
    dcc.Dropdown(
        id="species-dropdown",
        options=[{"label": s, "value": s} for s in df["species"].unique()],
        value="setosa",
        clearable=False,
    ),
    dcc.Graph(id="iris-graph"),
])

@app.callback(
    Output("iris-graph", "figure"),
    Input("species-dropdown", "value"),
)
def update_graph(species):
    filtered = df[df["species"] == species]
    return px.scatter(filtered, x="sepal_width", y="sepal_length", color="species")

if __name__ == "__main__":
    app.run(debug=True)