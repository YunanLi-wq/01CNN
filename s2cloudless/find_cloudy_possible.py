from s2cloudless.cloud_detector import S2PixelCloudDetector
import pandas as pd
from filefinder import finder
from Transfer import CSVtoARRAY
cloud_detector = S2PixelCloudDetector(
    threshold=0.7,
    average_over=4,
    dilation_size=2,
    all_bands=True
)

Dirs = finder().Dirs
crops = finder().fieldinformation

cloudyfolderpath = '2016_2020_Data_NDVI/'
resultpath = Dirs+'Data_True_color_clean/'
folders = finder().getdir_name(Dirs+cloudyfolderpath)

def cloudy_possible(CFT,Year):
    #
    dirfolder = Dirs+cloudyfolderpath+str(CFT)+'_'+str(Year)
    filesname = finder().getfile_name(dirfolder)
    filesname.sort()
    # print(filesname[1])
    for f in range(len(filesname)):
        print(filesname[f])
        df = pd.read_csv(dirfolder+'/'+filesname[f],index_col=0)
        image = CSVtoARRAY(CFT).change(df)
        cloud_mask = cloud_detector.get_cloud_probability_maps(image)
        # print(len(cloud_mask),len(cloud_mask[0]))
        result = []
        for column in range(len(cloud_mask)):
            for row in range(len(cloud_mask[column])):
                result.append(cloud_mask[column][row])
        df['cloudy_possible'] = result
        df.to_csv(dirfolder+'/'+filesname[f])
    # for
    # return cloud_mask
    # print(cloud_mask)

for i in range(len(crops)):
    CFT = crops['CTFieldID'][i]
    Year = crops['Cropping_years'][i]
    folder = str(CFT)+'_'+str(Year)
    if folder in folders:
        print('##########',i,'############', folder)
        cloudy_possible(CFT, Year)
# cloud_mask = cloud_detector.get_cloud_masks(field_image4[fi])