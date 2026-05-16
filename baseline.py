import pandas as pd
from filefinder import finder
from PIL import Image
import numpy as np

from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn import svm
from sklearn.metrics import accuracy_score, confusion_matrix, precision_score, recall_score, ConfusionMatrixDisplay
from sklearn.model_selection import RandomizedSearchCV, train_test_split

Traindir = 'Emergence/train/'
Testdir  = 'Emergence/test/'

B = 'before'
A = 'after'
listdir = [Traindir, Testdir]

listfolder = [B,A]
channel1 = []
channel2 = []
channel3 = []
result = []

# for dir in listdir:
for dir in ['stem/']:
    for folder in listfolder:
        filelist1 = finder().getfile_name(dir + folder)
        for f in range(len(filelist1)):

            im = Image.open(dir+folder+'/'+filelist1[f])
            width, height = im.size
            pixel_values = list(im.getdata())
            pixel_values = np.array(pixel_values).reshape((width, height, 3))
            x = int(width/2)
            y = int(height/2)
            channel1.append(pixel_values[x][y][0])
            channel2.append(pixel_values[x][y][1])
            channel3.append(pixel_values[x][y][2])
            if folder==B:
                result.append(0)
            else:
                result.append(1)

df = {'channel1':channel1,'channel2':channel2,'channel3':channel3,'result':result}
df = pd.DataFrame(df)

X = df.drop('result',axis = 1)
y = df['result']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

rf = RandomForestClassifier()
rf.fit(X_train, y_train)
y_pred = rf.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
print("RF Accuracy:", accuracy)

clf = svm.SVC(kernel='linear')
clf.fit(X_train, y_train)
y_pred = clf.predict(X_test)
print("SVM Accuracy:",accuracy_score(y_test, y_pred))

model = LogisticRegression(solver='liblinear', random_state=0)
model.fit(X_train, y_train)

y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
print("lg Accuracy:", accuracy)
