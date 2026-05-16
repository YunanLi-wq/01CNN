from keras.layers import ReLU, Dropout, Conv2D, Dense, BatchNormalization, Input, GlobalAveragePooling2D, MaxPooling2D, Concatenate
from keras.preprocessing.image import ImageDataGenerator
from keras.models import Model
from keras.callbacks import ModelCheckpoint, TensorBoard
import os
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2'
os.environ['KMP_DUPLICATE_LIB_OK'] = "TRUE"

NUM_CLASSES = 2
IMG_SIZE = (1000, 1500)
#The path of train set
train_dir = './CleanDataset/Emergence/train'
#The path of test set
valid_dir = './CleanDataset/Emergence/test'
saved_model_path = './CNN_1.h5'
epochs = 20
steps_per_epoch = 2
validation_steps = 2

import time
start = time.time()
def build_model():
    input = Input(shape=(128, 128,3 ))
    # x = Conv2D(filters=16, kernel_size=(3, 3), padding='Same')(input)
    x = MaxPooling2D(padding='Same')(input)
    # x = MaxPooling2D(padding='Same')(x)


    x = Conv2D(filters=8, kernel_size=(3, 3),strides=(2,2))(x)
    x = BatchNormalization()(x)
    x = ReLU()(x)
    x = Dropout(0.5)(x)
    x = Conv2D(filters=16, kernel_size=(3, 3), strides=(2,2))(x)
    x = BatchNormalization()(x)
    x = ReLU()(x)
    x = GlobalAveragePooling2D()(x)
    x = Dense(512, activation='relu')(x)
    x = Dense(128, activation='relu')(x)
    preds = Dense(NUM_CLASSES, activation='softmax')(x)

    return Model(inputs=input, outputs=preds)

model = build_model()
model.summary()
model.compile(loss='binary_crossentropy',
              optimizer='adam',
              metrics=['accuracy'])

########################################################################################################################
# Data enhancement technology, use rescale, shift width and shift height to change the image.
#########################################################################################################################
train_datagen = ImageDataGenerator(
	    rescale=1./255,
	    width_shift_range= 0.1,
		height_shift_range= 0.1,
#		zoom_range= (0.8,1.1),
		)

validation_datagen = ImageDataGenerator(
		rescale=1./255,
        width_shift_range= 0.1,
		height_shift_range= 0.1,
#		zoom_range= (0.8,1.1),
		)
# ########################################################################################################################
# # read train dataset
# #########################################################################################################################
train_generator = train_datagen.flow_from_directory(
		train_dir,
		target_size=IMG_SIZE,
		batch_size=16,
		class_mode='categorical', color_mode ='rgb' )

########################################################################################################################
# read test dataset
#########################################################################################################################
validation_generator = validation_datagen.flow_from_directory(
		valid_dir,
		target_size=IMG_SIZE,
		batch_size=16,
		class_mode='categorical',color_mode ='rgb')
#

check_pointer = ModelCheckpoint(filepath=saved_model_path, monitor='val_accuracy', verbose=1, save_best_only=True)
# ########################################################################################################################
# # Using TensorBoard to plot the accuracy and loss figure
# #########################################################################################################################
callbacks = TensorBoard(
    log_dir='./logs',
	histogram_freq=1,
	write_graph = True,
	write_images = True,
	update_freq = 5
)
model.fit_generator(
		train_generator,
		steps_per_epoch=steps_per_epoch,
		epochs=epochs,
		validation_data=validation_generator,
		validation_steps=validation_steps,
		callbacks=[check_pointer, callbacks]
)



end = time.time()
print('Running time: %s Seconds'%(end-start))
