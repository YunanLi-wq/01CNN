import ast
from Transfer import CSVtoARRAY
from filefinder import finder
import math
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import json
import os
from PIL import Image

from datetime import datetime, timedelta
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

Dirs = finder().Dirs
crops = finder().fieldinformation
cloudyfolderpath = 'Data_NDVI/'
folderspath = 'Data_True_color_csv/'

def strtolist(string):
    string = string.replace('[', '')
    string = string.replace(']', '')
    string = string.split()
    string = [int(x) for x in string]
    return string

def cloudythreshold(CFT,Year):
    # DrillingDate = crops[(crops['CTFieldID']==CFT)&(crops['Cropping_years']==Year)].DrillingDate.values[0]
    # DrillingDate = datetime.strptime(DrillingDate, '%Y-%m-%d')
    dirfoldercloudy = Dirs + cloudyfolderpath + str(CFT) + '_' + str(Year)
    dirfolder1 = Dirs + folderspath + str(CFT) + '_' + str(Year)
    filesname = finder().getfile_name(dirfoldercloudy)
    filesname.sort()
    band4 = []
    band3 = []
    band2 = []
    bandcloudy = []
    resultfiles = []
    #
    # finder().makedir(pngclean+str(CFT) + '_' + str(Year)+ '/')
    # finder().makedir(pngcloudy + str(CFT) + '_' + str(Year) + '/')
    for f in range(len(filesname)):
        dfcloudy = pd.read_csv(dirfoldercloudy + '/' + filesname[f], index_col=0)
        # dfcloudy = dfcloudy[dfcloudy['cloudy_possible']<=0.7]
        # indexlist = dfcloudy.index
        # if dfcloudy['cloudy_possible'].mean()<=0.7 and len(dfcloudy[dfcloudy['cloudy_possible']<=0.7])>=0.8*len(dfcloudy):
        resultfiles.append(filesname[f])
        bandcloudy.append(dfcloudy['cloudy_possible'].mean())
        df = pd.read_csv(dirfolder1 + '/' + filesname[f], index_col=0)
        # df = df[df.index.isin(indexlist)].reset_index(drop=True)
        ban4 = []
        ban3 = []
        ban2 = []
        for i in range(len(df)):
            string = df['True Color'][i]
            string = strtolist(string)
            ban4.append(string[0])
            ban3.append(string[1])
            ban2.append(string[2])
        band4.append(np.array(ban4).mean())
        band3.append(np.array(ban3).mean())
        band2.append(np.array(ban2).mean())

    dfresult = pd.DataFrame()
    dfresult['file'] = resultfiles
    dfresult['band4'] = band4
    dfresult['band3'] = band3
    dfresult['band2'] = band2
    dfresult['cloudy_possible'] = bandcloudy
    # dfresult1 = dfresult[dfresult['band4']<110].reset_index(drop=True)
    return dfresult


CFT = 51258
Year = 2018
folder = str(CFT)+'_'+str(Year)
df1 = cloudythreshold(CFT, Year)
df1.to_csv('test2.csv')
# df2, df1 = cloudythreshold(CFT, Year)
#
# df1.to_csv(Dirs+'True Color and Cloudy Possible/withoutoutliers/'+folder+'.csv')
# df2.to_csv(Dirs+'True Color and Cloudy Possible/withoutliers/'+folder+'.csv')