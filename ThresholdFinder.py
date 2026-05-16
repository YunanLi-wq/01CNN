from filefinder import finder
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from Transfer import CSVtoARRAY
from PIL import Image
# files = finder().getfile_name('/Users/liyunan/Downloads/Example data/Data_True_color_PNG/clean')
# result = []
# for i in files:
#     i = i.replace('png', 'csv')
#     result.append(i)
df = pd.read_csv('test2.csv',index_col=0)
# df = df[df['file'].isin(result)].reset_index(drop=True)

files = finder().getfile_name('/Users/liyunan/Data/download_data/Data_True_color_CSV/51258_2018/')
df_new = df[['file','band4','band3','band2']].copy()
files.sort()
cloudylist = []
for f in files:
    cloudy = pd.read_csv('/Users/liyunan/Data/download_data/Data_NDVI/51258_2018/'+f)
    cloudyvalue = cloudy['cloudy_possible'].mean()
    cloudylist.append(cloudyvalue)
print(cloudylist)
df_new['cloudy'] = cloudylist
df_new.to_csv('bands and cloudy.csv')
plt.figure(figsize=(20,10))
plt.scatter(cloudylist,df['band4'],c='red',label='Band4')
plt.scatter(cloudylist,df['band3'],c='green',label='Band3')
plt.scatter(cloudylist,df['band2'],c='blue',label='Band2')
plt.legend()
plt.grid(True)
plt.xlabel('Cloudy Possible')
plt.ylabel('Bands Value')
plt.savefig('test band and cloudy.png')
grayscalelist = []
for i in range(len(df_new)):
    red = df_new['band4'][i]
    green = df_new['band3'][i]
    blue = df_new['band2'][i]
    grayscale = 0.2126 * red + 0.7152 * green + 0.0722 * blue
    grayscalelist.append(grayscale)
df_new['grayscale'] = grayscalelist
plt.figure(figsize=(20,10))
plt.scatter(cloudylist,grayscalelist)
plt.axhline(y=110, color='r', linestyle='--', linewidth=2)

# Plotting vertical line
plt.axvline(x=0.7, color='r', linestyle=':', linewidth=2)
# plt.legend()
plt.grid(True)
plt.xlabel('Cloudy Possible')
plt.ylabel('grayscale index')
plt.savefig('test gray and cloudy2.png')
# dirfolder1 = '/Users/liyunan/Downloads/Example_data/Data_True_Color_csv/296_2018/'
# resultpath = '/Users/liyunan/Downloads/Example_data/Data_True_Color_PNG/296_2018/'
# for i in range(len(files)):
#     df1 = pd.read_csv(dirfolder1 + '/' + files[i], index_col=0)
#     images = CSVtoARRAY(296).change(df1, 'True Color')
#     im = Image.fromarray(images.astype(np.uint8))
#     im.save(resultpath + '/' + files[i][:-3] + 'png')
print(df_new[(df_new['grayscale']>110)&(df_new['cloudy']<0.7)])
print(df_new[(df_new['grayscale']<110)&(df_new['cloudy']>0.7)])