import datetime as dt

import matplotlib.pyplot as plt
import numpy as np

from sentinelhub import SHConfig, BBox, CRS, SentinelHubRequest, DataCollection, \
    MimeType, bbox_to_dimensions

from s2cloudless.cloud_detector import S2PixelCloudDetector
from s2cloudless.sentinelhub_masking import CloudMaskRequest, get_s2_evalscript
# import warnings
# warnings.filterwarnings("ignore")
# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""

print("SentinelHub : Sentinel 2 True Color Services")

from shapely.geometry import Point
from sentinelhub import WmsRequest, WcsRequest, MimeType, CRS, BBox,DataCollection
from sentinelhub import SHConfig
from sentinelhub import DataSource
from sentinelhub.io_utils import write_image
import datetime
import pandas as pd
import numpy as np
import ast
import geopy.distance
import math
import os
#
import matplotlib.pyplot as plt
import warnings
warnings.filterwarnings("ignore")
# CONFIDENTIAL SENTINEL HUB KEY
# instance_id: An instance ID for Sentinel Hub service used for OGC requests.
INSTANCE_ID = 'a713f8d4-2c45-4136-9841-dce1dcd29997'  # In case you put instance ID into configuration file you can leave this unchanged

if INSTANCE_ID:
    config = SHConfig()
    config.instance_id = INSTANCE_ID
else:
    config = None

cloud_detector = S2PixelCloudDetector(
    threshold=0.7,
    average_over=4,
    dilation_size=2,
    all_bands=True
)
#The sentinel hub layer is predefined in the Python scripts template on Sentinel hub.
#We want: 1)true color image from Sentinel 2 with orthorectified Top-Of-Atmosphere reflectance
#The predefined layer in Sentinel Hub is "TRUE-COLOR-S2-L1"
# field_layer = 'TRUE-COLOR-S2-L1C'
# field_layer = 'NDVI'
field_layer = 'BANDS-S2-L1C'
#assume this layer as constant for the present

#The date/time of acquisition:
at_date = '2020-05-06'

#specify the resolution of the images
res_x = 10
res_y = 10

# range(1)

def get_tc_field(myfield, mytime,heigh,wid):
    """
    returns the "WMS" object for a field at a specified acquisition date.
    image height will be 1000 pixels; width is automatically calculated.
    """
    tc_request = WmsRequest(
        data_collection=DataCollection.SENTINEL2_L2A,
        layer=field_layer,
        bbox=myfield,
        time=(mytime),
        height=heigh,
        width = wid,
        image_format=MimeType.TIFF,
        time_difference=datetime.timedelta(hours=2),
        config=config
        )
    return tc_request

def get_month_tc_field(myfield, startdate, enddate,heigh,wid):
    """
    returns the "WMS" object for a field at a specified acquisition date.
    image height will be 1000 pixels; width is automatically calculated.
    """
    tc_request = WmsRequest(
        data_collection=DataCollection.SENTINEL2_L2A,
        layer=field_layer,
        bbox=myfield,
        time=(startdate, enddate),
        height=heigh,
        width=wid,
        image_format=MimeType.TIFF,
        time_difference=datetime.timedelta(hours=2),
        config=config
        )
    return tc_request

# reading the boundaries box from the file
# Boundaries = pd.read_csv('../Boundaries_Box_field.csv',index_col='Unnamed: 0')
# Boundaries_remov = Boundaries.drop_duplicates()
# #Harvest file, including  drilling date and Harvest
#
# # harvest = pd.read_csv('../harvest.csv')
# harvest = pd.read_csv('../Harvesr_No_drilling.csv')
# har_drilling = harvest[harvest['DrillingDate']!=None]
# #store the field id
# fieldnum = har_drilling['CTFieldID'].value_counts().index.tolist()
# print(len(fieldnum))
#
#
# har_drilling = harvest[harvest['DrillingDate'].notnull()]
#
# har_fill_missing = har_drilling[['CTFieldID','CroppingYear','DrillingDate','HarvestDate']]
# # har_fill_missing = har_fill_missing[har_fill_missing['CroppingYear']>2015]
# har_fill_missing = har_fill_missing.reset_index(drop=True)
# har_fill_missing.HarvestDate = har_fill_missing.HarvestDate.fillna('nan')
# har_fill_missing[har_fill_missing['HarvestDate']]
# for i in range(len(har_fill_missing)):
#     if har_fill_missing['HarvestDate'][i]=='nan':
#         har_fill_missing['HarvestDate'][i] = str(har_fill_missing['CroppingYear'][i])+'-08-31'
Boundaries = pd.read_csv('../Field_information.csv',index_col='Unnamed: 0')
Boundaries_remov = Boundaries.drop_duplicates()
#Harvest file, including  drilling date and Harvest
# print(Boundaries_remov.columns)
har_fill_missing = pd.read_csv('../Field_information.csv',index_col='Unnamed: 0')
har_fill_missing = har_fill_missing.drop_duplicates().reset_index(drop=True)

def image(CTF, Year,Drilling,Harvedt):
    a = Boundaries_remov[Boundaries_remov['CTFieldID'] == CTF]['boundaries box'].values
    b = ast.literal_eval(a[0])
    lon1 = b[0]
    la1 = b[1]
    lon2 = b[2]
    la2 = b[3]
    coords_1 = [lon1, la1]
    # coords_2 = (0.34196291704723053, 52.0301291542115)
    coords_2 = [lon1, la2]
    coords_3 = [lon2, la1]
    # resolution 10m.
    heigh = int(geopy.distance.distance(coords_1, coords_2).m / 10)
    wid = int(geopy.distance.distance(coords_1, coords_3).m / 10)
    # CTF = 51258
    bendysh_wgs84 = b
    # let's define the bounding box
    field_bbox = BBox(bbox=bendysh_wgs84, crs=CRS.WGS84)
    print("Request WMS object......")

    print("Let's find out how many images are available for the month of May")

    wms_field = get_month_tc_field(field_bbox,Drilling,Harvedt,heigh,wid)
    # wms_field.data_folder='data'
    field_image4 = wms_field.get_data()
    # field_image4 = wms_field
    print('There are %d Sentinel-2 images available.' % len(field_image4))
    F = []
    for index, date in enumerate(wms_field.get_dates()):
        # print(' - image %d was taken on %s' % (index, date))
        F.append(str(CTF)+'_'+str(date)[0:10]+'.csv')
    return field_image4,F

def dirname(file_dir):
    for root, dirs, files in os.walk(file_dir):
#         print(root) #当前目录路径
        return dirs #当前路径下所有子目录
def filename(file_dir):
    for root, dirs, files in os.walk(file_dir):
#         print(root) #当前目录路径
        return files #当前路径下所有子目录
dirL = dirname('../Data_NDVI')
# notusingdir = []
# for idir in dirL:
#     files = filename('../Data_NDVI/'+idir)
#     # print(files)
#     if len(files)<=1:
#         notusingdir.append(idir)
# usingdir = []
# for d in dirL:
#     if d not in notusingdir:
#         usingdir.append(d)
# print(len(notusingdir))
# print(len(usingdir))
print(len(dirL))
# print(usingdir)
har_fill_missing['crop_year'] = har_fill_missing['CTFieldID'].astype(str)+'_'+har_fill_missing['Cropping_years'].astype(str)
# print(har_fill_missing.crop_year)
# finalfile = har_fill_missing.loc[har_fill_missing['crop_year'].isin(usingdir)]
finalfile = har_fill_missing.loc[har_fill_missing['crop_year'].isin(dirL)]
finalfile = finalfile.reset_index(drop=True)
# finalfile.to_csv('../Drilling_and_image1.csv')
# print(finalfile)

# finalfile = finalfile[['CTFieldID','CroppingYear']].drop_duplicates()
# print(finalfile)
# i = 0
for i in range(379,500):
    print('###################',i,'###########################')
    print(finalfile['CTFieldID'][i],finalfile['Cropping_years'][i],finalfile['DrillingDate'][i][0:10],
               finalfile['HarvestDate'][i][0:10])
    field_image4,F = image(finalfile['CTFieldID'][i],finalfile['Cropping_years'][i],finalfile['DrillingDate'][i][0:10],
            finalfile['HarvestDate'][i][0:10])
    files = filename('../Data_NDVI/'+finalfile['crop_year'][i])
    files.sort(reverse=False)

    if files == F:
        print(True)
    if files != F:
        for i in F:
            if i not in files:
                print('In field image not in folder',i)
        for i in files:
            if i not in F:
                print('In folder not in field image',i)

    print(len(files))
    print(len(F))
    if len(F)>1:
        print(files)
        print(F)
        print(F[-1][0:len(F[-1])-10])

        # dirn = '../Data_NDVI/'+finalfile['crop_year'][i]+'/'
        dirn = '../Data_NDVI/' + F[-1][0:len(F[-1])-10] + '/'

        for fi in range(len(field_image4)):
            ndvi = []
            for row in range(len(field_image4[fi])):
                for column in range(len(field_image4[fi][row])):
                    ndvi.append(field_image4[fi][row][column])
            cloudy = []
            table = pd.read_csv(dirn + F[fi],index_col='Unnamed: 0')
            cloud_mask = cloud_detector.get_cloud_masks(field_image4[fi])
            for r in range(len(cloud_mask)):
                for c in range(len(cloud_mask[r])):
                    cloudy.append(cloud_mask[r][c])
            table['Cloudy'] = cloudy
            table['All_bands'] = ndvi
            table.to_csv(dirn + F[fi])
        print(len(cloudy))
    # print(len(table))
        print(table.columns)
        print(cloud_mask.shape)

    # print(i[len(i)-14:len(i)-4])
# if files[] == day
# for i in [51258]:
#     field_image4 = image(i)

#
# cloud_prob = cloud_detector.get_cloud_probability_maps(field_image4[5])