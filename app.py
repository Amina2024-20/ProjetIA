

from google.colab import drive
drive.mount('/content/drive')


import os

app_dir = "/content/drive/MyDrive/streamlit_app"
os.makedirs(app_dir, exist_ok=True)

print("Dossier prêt :", app_dir)


!pip install streamlit pyngrok pillow tensorflow


import streamlit as st
import tensorflow as tf
import numpy as np
from PIL import Image

st.title("🌱 Plant Disease Detection")

st.write("Application Streamlit prête")


!npm install -g localtunnel
!lt --port 8501




print(train_generator.class_indices)


!pip install pyngrok


!pip install gradio tensorflow pillow numpy


import os
from pyngrok import ngrok
import threading
import time

# 1. Authentifier ngrok AVANT de lancer streamlit
os.system("ngrok authtoken 36mXdv3VsdCWzKKgXv9m9pDoISh_81rh5kExwg7C4gaMpjQ1k")

# 2. Lancer Streamlit dans un thread (pour ne pas bloquer la cellule)
def run_streamlit():
    os.system("streamlit run /content/drive/MyDrive/streamlit_app/app.py --server.port 8501")

threading.Thread(target=run_streamlit).start()

# 3. Attendre que Streamlit démarre
time.sleep(5)

# 4. Ouvrir un tunnel ngrok vers le port 8501
public_url = ngrok.connect(8501)
print("🌍 Voici le lien public pour ton app Streamlit :", public_url)


!pip install streamlit tensorflow pillow pandas
