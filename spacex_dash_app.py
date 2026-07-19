import dash
from dash import dcc, html, Input, Output
import pandas as pd
import plotly.express as px

# Load data
df = pd.read_csv("spacex_launch_dash.csv")

# Initialize app
app = dash.Dash(__name__)
app.title = "SpaceX Launch Dashboard"

# Get unique launch sites
launch_sites = df['LaunchSite'].unique()
site_options = [{'label': 'All Sites', 'value': 'ALL'}] + [
    {'label': site, 'value': site} for site in launch_sites
]

app.layout = html.Div([
    html.H1("SpaceX Launch Records Dashboard", style={'textAlign': 'center'}),

    html.Div([
        html.Label("Select Launch Site:"),
        dcc.Dropdown(id='site-dropdown', options=site_options, value='ALL', placeholder="Select a Launch Site")
    ], style={'width': '50%', 'margin': 'auto'}),

    html.Br(),

    html.Div(dcc.Graph(id='success-pie-chart')),

    html.Br(),

    html.Div([
        html.Label("Payload Mass Range (kg):"),
        dcc.RangeSlider(
            id='payload-slider',
            min=0, max=16000, step=1000,
            marks={i: str(i) for i in range(0, 17000, 2000)},
            value=[0, 16000]
        )
    ], style={'width': '80%', 'margin': 'auto'}),

    html.Br(),

    html.Div(dcc.Graph(id='success-payload-scatter-chart'))
])

@app.callback(
    Output('success-pie-chart', 'figure'),
    Input('site-dropdown', 'value')
)
def update_pie(site):
    if site == 'ALL':
        fig = px.pie(df, names='Class', title='Total Success vs Failure',
                     labels={'Class': 'Outcome'}, 
                     color_discrete_map={0: 'red', 1: 'green'})
    else:
        filtered = df[df['LaunchSite'] == site]
        fig = px.pie(filtered, names='Class', title=f'Success vs Failure for {site}',
                     labels={'Class': 'Outcome'},
                     color_discrete_map={0: 'red', 1: 'green'})
    fig.update_traces(textinfo='percent+label')
    return fig

@app.callback(
    Output('success-payload-scatter-chart', 'figure'),
    [Input('site-dropdown', 'value'), Input('payload-slider', 'value')]
)
def update_scatter(site, payload_range):
    low, high = payload_range
    mask = (df['PayloadMass'] >= low) & (df['PayloadMass'] <= high)
    filtered = df[mask]

    if site != 'ALL':
        filtered = filtered[filtered['LaunchSite'] == site]

    fig = px.scatter(filtered, x='PayloadMass', y='Class', color='BoosterVersion',
                     title='Payload Mass vs Landing Outcome',
                     labels={'PayloadMass': 'Payload Mass (kg)', 'Class': 'Landing Success'},
                     size='PayloadMass')
    return fig

if __name__ == '__main__':
    app.run_server(debug=True)
