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

predictfolder = Dirs + 'Data_True_color_csv_predict/'
finder().makedir(predictfolder)

resultpath = Dirs+'Data_True_color_clean/'
finder().makedir(resultpath)

removebound = Dirs+'Data_True_color_clean_remove_24boundaries/'
finder().makedir(removebound)

pngpath = Dirs+ 'Data_True_color_PNG/'
folders = finder().getdir_name(Dirs+folderspath)
pngclean = pngpath+'clean/'
finder().makedir(pngclean)
pngcloudy = pngpath+'cloudy/'
finder().makedir(pngcloudy)


print("2016 to 2020 the bed-ids number is:",len(crops))
# crops = crops[~crops['DrillingDate'].isna()].reset_index(drop=True)
# print("The Bed-ids have the drilling date:",len(crops))

def strtolist(string):
    string = string.replace('[', '')
    string = string.replace(']', '')
    string = string.split()
    string = [int(x) for x in string]
    return string
def PolygonBoundaries(CFT):
    newcrop = crops[crops['CTFieldID']==CFT].reset_index(drop=True)
    newfld = json.loads(newcrop['24m_boundaries'][0])
    return newfld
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
        # print(filesname[f][:-3])
        original = pngpath+str(CFT) + '_' + str(Year)+ '/' + filesname[f][:-3]+'png'
        target =pngclean + filesname[f][:-3]+'png'
        target2 =pngcloudy+ filesname[f][:-3]+'png'
        dfcloudy = pd.read_csv(dirfoldercloudy + '/' + filesname[f], index_col=0)
        # dfcloudy = dfcloudy[dfcloudy['cloudy_possible']<=0.7]
        # indexlist = dfcloudy.index
        if dfcloudy['cloudy_possible'].mean()<=0.7 and len(dfcloudy[dfcloudy['cloudy_possible']<=0.7])>=0.8*len(dfcloudy):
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
            if np.array(ban4).mean()<110:
                shutil.copyfile(original, target)
            else:
                shutil.copyfile(original, target2)

            band4.append(np.array(ban4).mean())
            band3.append(np.array(ban3).mean())
            band2.append(np.array(ban2).mean())

    dfresult = pd.DataFrame()
    dfresult['file'] = resultfiles
    dfresult['band4'] = band4
    dfresult['band3'] = band3
    dfresult['band2'] = band2
    dfresult['cloudy_possible'] = bandcloudy
    dfresult1 = dfresult[dfresult['band4']<105].reset_index(drop=True)
    ##find clean date
    finder().makedir(predictfolder+str(CFT) + '_' + str(Year)+ '/')
    Dates = []
    for i in range(len(dfresult1)):
        # print(dfresult1['file'][i][-14:-4])
        date = dfresult1['file'][i][-14:-4]
        # date = datetime.strptime(date, '%Y-%m-%d')
        # print(date-DrillingDate)
        Dates.append(date)
    dfresult1['Date'] = Dates
    for i in range(1, len(dfresult1)):
        values1 = pd.read_csv(dirfolder1+'/'+dfresult1['file'][i-1])
        values2 = pd.read_csv(dirfolder1 +'/'+ dfresult1['file'][i])
        day1 = dfresult1['Date'][i-1]
        day2 = dfresult1['Date'][i]
        day1 = datetime.strptime(day1, '%Y-%m-%d')
        day2 = datetime.strptime(day2, '%Y-%m-%d')
        delta = day2 - day1
        # d is how many days to day1, (delta-d) is how many days to day2
        # print(day1,delta)

        for d in range(delta.days+1):
            d1 = d
            d2 = delta.days - d
            w1 = d1/delta.days
            w2 = d2/delta.days
            values = pd.DataFrame()
            values['Longitude'] = values1['Longitude']
            values['Latitude'] = values1['Latitude']
            values['Pixel'] = values1['Pixel']
            # values = values1[['Longitude','Latitude','Pixel']]
            results = []
            for v in range(len(values1)):
                string1 = values1['True Color'][v]
                string2 = values2['True Color'][v]
                string1 = strtolist(string1)
                string2 = strtolist(string2)
                band4 = string1[0]*w2+string2[0]*w1
                band3 = string1[1]*w2+string2[1]*w1
                band2 = string1[2] * w2 + string2[2] * w1
                # band1 = string1[3] * w2 + string2[3] * w1
                r = '['+str(math.ceil(band4))+' '+str(math.ceil(band3))+' '+str(math.ceil(band2))+' '+'255'+']'
                results.append(r)
            values['True Color'] = results
            day = day1 + timedelta(days=d)
            values.to_csv(predictfolder+str(CFT)+'_'+str(Year)+ '/'+str(CFT)+'_'+str(day)[0:10]+'.csv')
            # print(d, day)



    return dfresult, dfresult1
def Remove_boundaries_folder(CFT,Year):
    dirfolder1 =predictfolder + str(CFT) + '_' + str(Year)
    files = finder().getfile_name(dirfolder1)
    files.sort()
    for i in files:
        if 'csv' not in i:
            files.remove(i)
    print(files)
    # dfnoneed, dfresult = cloudythreshold(CFT, Year)
    df =  pd.read_csv(dirfolder1+'/'+files[0],index_col=0)
    reindex = []
    newfld = PolygonBoundaries(CFT)
    poly = Polygon(newfld)
    for i in range(len(df)):
        point = Point(float(df['Longitude'][i]), float(df['Latitude'][i]))
        if poly.contains(point) == True:
            reindex.append(i)
    # finder().makedir(removebound + str(CFT) + '_' + str(Year))
    for i in range(len(files)):
        df1 = pd.read_csv(dirfolder1 + '/' + files[i], index_col=0)
        images = CSVtoARRAY(CFT).change(df1, 'True Color')
        im = Image.fromarray(images.astype(np.uint8))
        im.save(resultpath + '/' + files[i][:-3] + 'png')

        df1.loc[~df1.index.isin(reindex), 'True Color'] = '[255 255 255 255]'
        images = CSVtoARRAY(CFT).change(df1,'True Color')
        # print(images[0])
        im = Image.fromarray(images.astype(np.uint8))
        im.save(removebound +'/'+files[i][:-3]+'png')



#
# df = pd.DataFrame()
# dfbefore = pd.DataFrame()
for i in range(109, len(crops)):
    CFT = crops['CTFieldID'][i]
    Year = crops['Cropping_years'][i]
    folder = str(CFT)+'_'+str(Year)

    if folder in folders:
        print('##########',i,'############', folder)
        # df2, df1 = cloudythreshold(CFT, Year)
        # df1.to_csv(Dirs+'True Color and Cloudy Possible/withoutoutliers/'+folder+'.csv')
        # df2.to_csv(Dirs+'True Color and Cloudy Possible/withoutliers/'+folder+'.csv')

        # df = pd.concat([df,df1])
        # dfbefore = pd.concat([dfbefore,df2])
        Remove_boundaries_folder(CFT, Year)
# print(df)
# print(dfbefore)
# df.to_csv('True color images after remove outliers.csv')
# dfbefore.to_csv('True color images before remove outliers.csv')

# print(CSVtoARRAY(296).change(crops))