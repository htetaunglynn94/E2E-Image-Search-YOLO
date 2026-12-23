import torch
import torchvision
import ultralytics
import cv2
import streamlit

print("PyTorch:", torch.__version__)
print("Torchvision:", torchvision.__version__)
print("ROCm:", torch.version.hip)
print("GPU available:", torch.cuda.is_available())

if torch.cuda.is_available():
    print("GPU:", torch.cuda.get_device_name(0))