from datetime import datetime
import pandas as pd
from filefinder import finder

dirs = '/Users/liyunan/Data/weather_data/AdconData/AirTemperature/'

stationlist = pd.read_csv('Field and Station distance.csv',index_col=0)
fieldlist = pd.read_csv('Field_information_winter_wheat.csv',index_col=0)
fieldlist = fieldlist[~fieldlist['DrillingDate'].isna()].reset_index(drop=True)
# print(len(fieldlist))
for field in range(0, len(fieldlist)):
# for field in range(183,184):
    fieldid = fieldlist.CTFieldID[field]
    year = fieldlist.Cropping_years[field]
    startdate = fieldlist.DrillingDate[field]
    enddate = str(year)+'-08-31'
    d1 = datetime.strptime(startdate[0:10], "%Y-%m-%d")
    d2 = datetime.strptime(enddate, "%Y-%m-%d")

    delta = d2 - d1
    if delta.days<0:
        startdate = str(year-1)+startdate[4:]

    stationname = stationlist[stationlist['CTFieldID']==fieldid].Station_name.values[0]

    print('#######',field,'****',fieldid, year, stationname, '##########')
    folder = dirs+stationname+'/'
    temp1 = pd.read_csv(folder+'Data'+str(year-1)+'.csv', index_col=0)
    temp2 = pd.read_csv(folder+'Data'+str(year)+'.csv', index_col=0)
    df = pd.concat([temp1,temp2]).reset_index(drop=True)

    df['Date'] = pd.to_datetime(df['Date'])
    df = df.set_index(['Date'],drop=True)
    df = df[startdate:enddate].reset_index()
    # print(startdate,enddate,df)


    Tcentra = (df.AirTemperature_min[0] + df.AirTemperature_max[0]) / 2
    tsum = Tcentra
    tsumlist = [tsum]
    for i in range(1,len(df)):
        Tcentra = (df.AirTemperature_min[i]+df.AirTemperature_max[i])/2
        if Tcentra<=0:
            Tsum = tsumlist[i-1]
            tsumlist.append(round(Tsum,2))
            # print(Tcentra, tsumlist)
        else:
            Tsum = tsumlist[i-1]+Tcentra
            tsumlist.append(round(Tsum,2))
            # print(Tcentra,tsumlist)
    df['Tsum'] = tsumlist
    df.to_csv('./Tsum/'+str(fieldid)+'_'+str(year)+'.csv')


