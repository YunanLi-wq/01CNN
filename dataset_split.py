import pandas as pd
import os
from filefinder import finder
import shutil

finder().makedir('Emergence')
finder().makedir('Emergence/before')
finder().makedir('Emergence/after')

finder().makedir('stem')
finder().makedir('stem/before')
finder().makedir('stem/after')

# dirs = '/Users/liyunan/Data/weather_data/AdconData/AirTemperature/'

stationlist = pd.read_csv('Field and Station distance.csv',index_col=0)
fieldlist = pd.read_csv('Field_information_winter_wheat.csv',index_col=0)
fieldlist = fieldlist[~fieldlist['DrillingDate'].isna()].reset_index(drop=True)
for field in range(0, len(fieldlist)):
# for field in range(1150, 1151):
    fieldid = fieldlist.CTFieldID[field]
    year = fieldlist.Cropping_years[field]
    print('#######',field,'****',fieldid, year, '##########')

    df = pd.read_csv('./Tsum/'+str(fieldid)+'_'+str(year)+'.csv',index_col=0)
    dfcleandys = pd.read_csv('/Users/liyunan/Downloads/Example_data/True Color and Cloudy Possible/withoutoutliers/'
                             +str(fieldid)+'_'+str(year)+'.csv',index_col=0)
    beforeemergence = list(df[df['Tsum']<=150].Date)
    afteremergence = list(df[(df['Tsum']>150)&(df['Tsum']<=450)].Date)
    dfcleandys[['CTFieldID', 'Date']] = dfcleandys['file'].str.split('_', expand=True)
    dfcleandys['Date'] = dfcleandys['Date'].replace('.csv','',regex = True)
    # print(dfcleandys)
    beforefilelist = list(dfcleandys[dfcleandys['Date'].isin(beforeemergence)].file)
    afterfilelist = list(dfcleandys[dfcleandys['Date'].isin(afteremergence)].file)
    folders = './Data_True_color_clean_remove_24boundaries/'
    files = finder().getfile_name(folders)
    for f in beforefilelist:
        f = f.replace('csv','png')
        if f in files:
            original = folders + f
            target = './Emergence/before/' + f
            shutil.copyfile(original, target)
    for f in afterfilelist:
        f = f.replace('csv', 'png')
        if f in files:
            original = folders + f
            target = './Emergence/after/' + f
            shutil.copyfile(original, target)

