import pandas as pd 
import plotly.graph_objects as go

#load the csv file
df = pd.read_csv('can_data.csv')
#remove all "analogue inputs"
analogue_col = [col for col in df.columns if 'Analog Input' in col and df[col].nunique() == 1]
df_cleaning = df.drop(columns = analogue_col)

#plotRPMandTP overtime
fig = go.Figure()
fig.add_trace(go.Scatter(x=df_cleaning['Time'], y=df_cleaning['RPM'], mode='lines', name='RPM'))
fig.add_trace(go.Scatter(x=df_cleaning['Time'], y=df_cleaning['TPS'], mode='lines', name='TPS'))

#adding titles and labels to the graph
fig.update_layout(
    title='RPM and TPS over Time',
    xaxis_title='Time (s)',
    yaxis_title='Value',
    legend_title='Measurement'
)

#show the plot
fig.show()




 
