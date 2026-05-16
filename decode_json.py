import json
import numpy as np
import pandas as pd
from filefinder import finder
from Transfer import CSVtoARRAY
from PIL import Image
from shapely.geometry import Point, Polygon
Dirs = finder().Dirs
crops = finder().fieldinformation
cloudyfolderpath = '2016_2020_Data_NDVI/'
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

# crops = finder().fieldinformation

# filename = 'FIELDForYunan.json'
# with open(filename) as file_object:
#         # store file data in object
#         data = json.load(file_object)
# ids = []
# for D in data:
#         ids.append(D['CTFieldID'])
#
# print(crops[crops['CTFieldID'].isin(ids)].CTFieldID)
# print(ids)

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
    newfld = CSVtoARRAY(CFT).PolygonBoundaries()
    poly = Polygon(newfld)
    for i in range(len(df)):
        point = Point(float(df['Longitude'][i]), float(df['Latitude'][i]))
        if poly.contains(point) == True:
            reindex.append(i)
    finder().makedir(removebound + str(CFT) + '_' + str(Year))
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

# Remove_boundaries_folder(51258,2018)
crop = crops.drop(['Polygon boundaries', 'boundaries box',  'HarvestDate',
       'Crop_name', '24m_boundaries', 'Bed_id'],axis=1)
crop = crop.drop_duplicates().reset_index()
print("2016 to 2020 the bed-ids number is:",len(crop))
crops = crop[~crop['DrillingDate'].isna()].reset_index(drop=True)
print("The Bed-ids have the drilling date:",len(crops))
print(crop.columns)
print("Field number", len(crop['CTFieldID'].drop_duplicates()))

print("Farm numbers",len(crop['CTFarmID'].drop_duplicates()))
count = crop['CTFieldID'].value_counts()
# count = pd.DataFrame(count)
print(count[count.values==4])
print(len(count[count.values==3]))
print(len(count[count.values==2]))
print(len(count[count.values==1]))
# crops.CT

count = crops['CTFieldID'].value_counts()
# count = pd.DataFrame(count)
print(count[count.values==4])
print(len(count[count.values==3]))
print(len(count[count.values==2]))
print(len(count[count.values==1]))