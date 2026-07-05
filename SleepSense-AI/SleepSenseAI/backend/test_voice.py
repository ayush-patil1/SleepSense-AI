import os
import numpy as np
import tensorflow as tf

# Force test on CPU
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "2"

model_path = os.path.join("app", "Models", "voice_model.h5")
print("Loading voice model...")
model = tf.keras.models.load_model(model_path)
print("Input shape:", model.input_shape)

import librosa
# Generate synthetic audio to test (1 second of sine wave = typical speech)
sr = 22050
duration = 2.5
t = np.linspace(0, duration, int(sr * duration))
audio = np.sin(2 * np.pi * 440 * t).astype(np.float32)  # 440Hz tone

mfccs = np.mean(librosa.feature.mfcc(y=audio, sr=sr, n_mfcc=40).T, axis=0)
v_input = np.expand_dims(np.expand_dims(mfccs, axis=0), axis=2)
print("MFCC input shape:", v_input.shape)

v_input_tensor = tf.constant(v_input, dtype=tf.float32)

print("Running inference on CPU...")
with tf.device('/CPU:0'):
    v_probs = model(v_input_tensor, training=False).numpy()[0]

print("Voice probs:", v_probs.tolist())
# Classes: 0:Neutral, 1:Calm, 2:Happy, 3:Sad, 4:Angry, 5:Fear, 6:Disgust, 7:Surprise
labels = ['Neutral','Calm','Happy','Sad','Angry','Fear','Disgust','Surprise']
for label, prob in zip(labels, v_probs):
    print(f"  {label}: {prob:.4f}")
v_risk = float(sum(v_probs[3:7]))
print(f"v_risk (Sad+Angry+Fear+Disgust): {v_risk:.4f}")
