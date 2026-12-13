import numpy as np
from keras.models import Sequential
from keras.layers import Dense, Dropout, Flatten, Conv2D, MaxPooling2D, Rescaling
from keras.optimizers import Adam
from keras.utils import image_dataset_from_directory

# 1. Load images from data/train and data/test
train_dir = 'data/train'
val_dir = 'data/test'

train_generator = image_dataset_from_directory(
    train_dir,
    image_size=(48, 48),
    batch_size=64,
    color_mode="grayscale",
    label_mode='categorical'
)

validation_generator = image_dataset_from_directory(
    val_dir,
    image_size=(48, 48),
    batch_size=64,
    color_mode="grayscale",
    label_mode='categorical'
)

# 2. Exact same CNN architecture as Emojify.py + Rescaling layer
face_model = Sequential()
face_model.add(Rescaling(1./255, input_shape=(48, 48, 1)))
face_model.add(Conv2D(32, kernel_size=(3, 3), activation='relu'))
face_model.add(Conv2D(64, kernel_size=(3, 3), activation='relu'))
face_model.add(MaxPooling2D(pool_size=(2, 2)))
face_model.add(Dropout(0.25))

face_model.add(Conv2D(128, kernel_size=(3, 3), activation='relu'))
face_model.add(MaxPooling2D(pool_size=(2, 2)))
face_model.add(Conv2D(128, kernel_size=(3, 3), activation='relu'))
face_model.add(MaxPooling2D(pool_size=(2, 2)))
face_model.add(Dropout(0.25))

face_model.add(Flatten())
face_model.add(Dense(1024, activation='relu'))
face_model.add(Dropout(0.5))
face_model.add(Dense(7, activation='softmax'))

# 3. Compile and train for 50 epochs
face_model.compile(
    loss='categorical_crossentropy',
    optimizer=Adam(learning_rate=0.0001),
    metrics=['accuracy']
)

face_model_info = face_model.fit(
    train_generator,
    steps_per_epoch=28709 // 64,
    epochs=50,
    validation_data=validation_generator,
    validation_steps=7178 // 64
)

# 4. Save the trained weights
face_model.save_weights('recognition_model.weights.h5')
print("Training complete! Saved weights to recognition_model.weights.h5")