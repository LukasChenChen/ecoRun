##create a map

import plotly.express as px
import pandas as pd
import numpy as np

# define the headers here
fields = ['latdec','londec', 'UniqSysID', 'LocCounty']

filename = "selected-topo.csv"

# df = pd.read_csv(filename)

size = []

size = [100 for i in range(76)] 
 
for i in range(len(size)):
    if i > 76:
        size[i] = 0


df = pd.read_csv(filename, usecols=fields)
# print(df)

fig = px.scatter_mapbox(df, lat="latdec", lon="londec", 
                        color_discrete_sequence=["black"], zoom=3, height=300, width=500)
fig.update_layout(mapbox_style="open-street-map")
fig.update_layout(margin={"r":0,"t":0,"l":0,"b":0})
fig.update_geos(resolution=50)
fig.show()

