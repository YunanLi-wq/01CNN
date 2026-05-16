import ast
import pandas as pd
from filefinder import finder
import numpy as np
import matplotlib.pyplot as plt
import json
import os

from datetime import datetime
import dateutil.parser

from shapely import wkb
import pyproj
import utm

import pymongo
import bokeh.models as bkm
from bokeh.io import output_file, save
import bokeh.palettes as pal

import shapely.geometry as shpgeo
import shapely.wkt
from shapely.geometry import Point, Polygon
from shapely import geometry

import geopy.distance
import shutil

class CSVtoARRAY:

    def __init__(self,CTF):
        self.CTF = CTF
        crops = finder().fieldinformation
        Boundaries = finder().fieldinformation
        # Boundaries = pd.read_csv('Field_information_winter_wheat.csv', index_col='Unnamed: 0')
        Boundaries_remov = Boundaries.drop_duplicates()
        self.Boundaries_remov = Boundaries_remov
        self.crops = crops
        a = Boundaries_remov[Boundaries_remov['CTFieldID'] == CTF]['boundaries box'].values
        b = ast.literal_eval(a[0])
        lon1 = b[0]
        la1 = b[1]
        lon2 = b[2]
        la2 = b[3]
        # print(a)
        coords_1 = [la1, lon1]
        coords_2 = [la2, lon1]
        coords_3 = [la1, lon2]
        # resolution 10m.
        heigh = int(geopy.distance.distance(coords_1, coords_2).m )
        width = int(geopy.distance.distance(coords_1, coords_3).m )

        self.heigh = heigh
        self.width = width
        # self.year = year
    def change(self,df,columnname ):
        rows = []
        for i in range(0,len(df)+self.width,self.width):
            rows.append(i)
        colunns = []
        for n in range(len(rows)-1):
            start = rows[n]
            end = rows[n+1]
            rowvalue =[]
            for i in range(start,end):
                string = df[columnname][i]
                string = string.replace('\n',' ')
                string = string.replace('[', '')
                string = string.replace(']', '')
                string = string.split()
                string = [int(x) for x in string]
                if columnname == 'True Color':
                    rowvalue.append(string)
                else:
                    rowvalue.append(string)
            colunns.append(rowvalue)
        colunns = np.array(colunns)
        return colunns
    def truecolorstrtolist(self,string):
        string = string.replace('[', '')
        string = string.replace(']', '')
        string = string.split()
        string = [int(x) for x in string]
        return string

    def PolygonBoundaries(self):
        crops = self.crops
        newcrop = crops[crops['CTFieldID'] == self.CTF].reset_index(drop=True)
        newfld = json.loads(newcrop['24m_boundaries'][0])
        return newfld
