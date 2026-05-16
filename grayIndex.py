import json

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from PIL import Image
import os
import shutil

def getfile_name(file_dir):
    for root, dirs, files in os.walk(file_dir):
        #  print(root) #当前目录路径
        #  print(dirs) #当前路径下所有子目录
        #  print(files) #当前路径下所有非目录子文件
        return files


def getdir_name( file_dir):
    for root, dirs, files in os.walk(file_dir):
        #  print(root) #当前目录路径
        #  print(dirs) #当前路径下所有子目录
        #  print(files) #当前路径下所有非目录子文件
        return dirs


def makedir(pathname):
    if not os.path.exists(pathname):
        os.mkdir(pathname)
def stringtolist(string):
    string = string.replace('[', '')
    string = string.replace(']', '')
    string = string.split()
    string = [int(x) for x in string]
    return string
dirs = '/Users/liyunan/Downloads/Example_data/Data_True_Color_csv/'
PNGdir = '/Users/liyunan/Downloads/Example_data/Data_True_Color_PNG/'
cloudydir = '/Users/liyunan/Downloads/Example_data/2016_2020_Data_NDVI/'
folderlist = getdir_name(dirs)
noisedir = '/Users/liyunan/Downloads/Example_data/NoisePNG'
cleandir = '/Users/liyunan/Downloads/Example_data/CleanPNG'
resultdir = './NoiseAndCleanInfor/'
makedir(noisedir)
makedir(cleandir)
makedir(resultdir)
for n in range(len(folderlist)):
    folder = folderlist[n]
    field = int(folder.split('_')[0])
    print(n,'----',field)
    files = getfile_name(dirs+folder)
    files = [x  for x in files if 'csv' in x]
    cleanlist = []
    noiselist = []
    for f in files:
        # print(f)
        file = dirs+folder+'/'+f
        df = pd.read_csv(file,index_col=0)

        #step1 prepare the dataset
        # dfcloudy = pd.read_csv(cloudydir+folder+'/'+f)
        # band4 = []
        # band3 = []
        # band2 = []
        # grayindex = []
        # for i in range(len(df)):
        #     string = df['True Color'][i]
        #     band = stringtolist(string)
        #     red = band[0]
        #     green = band[1]
        #     blue = band[2]
        #     band4.append(red)
        #     band3.append(green)
        #     band2.append(blue)
        #     grayscale = 0.2126 * red + 0.7152 * green + 0.0722 * blue
        #     grayindex.append(grayscale)
        # df['Band4Red'] = band4
        # df['Band3Green'] = band3
        # df['Band2Blue'] = band2
        # df['grayindex'] = grayindex
        # df['cloudy_possible'] = list(dfcloudy['cloudy_possible'])
        # df.to_csv(file)
        newf = f.replace('csv','png')
        src = PNGdir+folder+'/'+newf

        if df['cloudy_possible'].mean()<0.7:
            if df['grayindex'].mean()>90:
                noiselist.append(newf)
                dst = noisedir
                shutil.copy(src, dst)
            else:
                cleanlist.append(newf)
                dst = cleandir
                shutil.copy(src, dst)
    fileinfor = {'folder':folder, 'cleanlist':cleanlist,'noiselist':noiselist}
    with open(resultdir+folder+'.txt',"w") as fp:
        json.dump(fileinfor,fp)
    # print(type(fileinfor))
        # print(df)