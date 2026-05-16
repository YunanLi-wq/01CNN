import os

import numpy as np
import pandas as pd
from filefinder import finder
from Transfer import CSVtoARRAY
import shutil

Dirs = finder().Dirs
folders = Dirs+'Data_True_color(40000-41000)/'
folderlist = finder().getdir_name(folders)
all = []
print(len(finder().getfile_name('Data_True_color_clean_remove_24boundaries')))
print(len(finder().getfile_name('Data_True_color_clean')))
# for folder in folderlist:
#     if 'remove' in folder:
#         files = finder().getfile_name(folders + folder)
#         for f in files:
#             original = folders + folder+'/'+f
#             target = './Data_True_color_clean_remove_24boundaries/'+f
#             shutil.copyfile(original, target)
#     else:
#         files = finder().getfile_name(folders + folder)
#         for f in files:
#             original = folders + folder + '/' + f
#             target = './Data_True_color_clean/' + f
#             shutil.copyfile(original, target)

# files1 = finder().getfile_name('./Data_True_color_clean')
# files2 = finder().getfile_name('./Data_True_color_clean_remove_24boundaries')
# files = list(set(files1)-set(files2))
# for f in files:
#     if 'DS_Store' in f:
#         os.remove('./Data_True_color_clean_remove_24boundaries/'+f)
# for f in files2:
#     if f not in files1:
#         print(f)
# print(len(files),len(files1),len(files2))

#     if 'remove' in folder:
#         files = finder().getfile_name(folders + folder)
#         print(folder,len(files))
#         all = all+files
# print(len(all)

#10286