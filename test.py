####### DEVICE AVAILABILITY TEST #######
# import torch
# print("CUDA available:", torch.cuda.is_available())

####### METADATA SAVEING TEST #######
from utils import save_metadata
dct = {"Htet":1, "Aung":[1,2,3,4], "Lynn":["dog","cat"]}
save_metadata(dct, "test_data")