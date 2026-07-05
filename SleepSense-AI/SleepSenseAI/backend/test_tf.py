import os
import numpy as np
import tensorflow as tf
from tensorflow.keras.models import load_model

model_path = os.path.join("app", "Models", "voice_model.h5")
print("Loading model...")
model = load_model(model_path)
print("Model loaded.")

# Dummy input, adjust shape based on your model
# mfcc usually shape (1, 40, 1) or (1, 40, time, 1)
# let's find out the expected shape
print("Expected shape:", model.input_shape)
dummy_input = np.random.rand(1, model.input_shape[1], model.input_shape[2], model.input_shape[3] if len(model.input_shape)>3 else 1).astype(np.float32)

print("Running predict...")
try:
    res1 = model.predict(dummy_input, verbose=0)
    print("Predict succeeded")
except Exception as e:
    print("Predict failed:", e)

print("Running direct call...")
try:
    res2 = model(dummy_input, training=False).numpy()
    print("Direct call succeeded")
except Exception as e:
    print("Direct call failed:", e)
