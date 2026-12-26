####### DEVICE AVAILABILITY TEST #######
# import torch
# print("CUDA available:", torch.cuda.is_available())

####### METADATA SAVEING TEST #######
from src.utils import save_metadata, load_metadata, get_unique_classes_counts
from pathlib import Path
import json

# Sample metadata
metadata = [
    {
        "imge_path": "dataset/raw/images/image_001.jpg",
        "detections": [
            {"class": "person", "confidence": 0.3, "bbox": [40, 60, 180, 330], "count": 3},
            {"class": "person", "confidence": 0.3, "bbox": [210, 70, 350, 340], "count": 3},
            {"class": "person", "confidence": 0.3, "bbox": [380, 80, 510, 345], "count": 3},
            {"class": "car", "confidence": 0.3, "bbox": [520, 160, 850, 390], "count": 2},
            {"class": "car", "confidence": 0.3, "bbox": [870, 170, 1150, 400], "count": 2},
            {"class": "dog", "confidence": 0.3, "bbox": [100, 370, 250, 520], "count": 1}
        ],
        "total_objects": 6,
        "unique_classes": ["person", "car", "dog"],
        "class_counts": {"person": 3, "car": 2, "dog": 1}
    },
    {
        "imge_path": "dataset/raw/images/image_002.jpg",
        "detections": [
            {"class": "person", "confidence": 0.3, "bbox": [70, 90, 220, 360], "count": 1},
            {"class": "car", "confidence": 0.3, "bbox": [300, 180, 650, 430], "count": 1},
            {"class": "dog", "confidence": 0.3, "bbox": [700, 250, 850, 410], "count": 3},
            {"class": "dog", "confidence": 0.3, "bbox": [870, 260, 1020, 420], "count": 3},
            {"class": "dog", "confidence": 0.3, "bbox": [1040, 270, 1190, 430], "count": 3}
        ],
        "total_objects": 5,
        "unique_classes": ["person", "car", "dog"],
        "class_counts": {"person": 1, "car": 1, "dog": 3}
    },
    {
        "imge_path": "dataset/raw/images/image_003.jpg",
        "detections": [
            {"class": "person", "confidence": 0.3, "bbox": [100, 100, 250, 380], "count": 2},
            {"class": "person", "confidence": 0.3, "bbox": [300, 110, 450, 390], "count": 2}
        ],
        "total_objects": 2,
        "unique_classes": ["person"],
        "class_counts": {"person": 2}
    }
]

# data_path = save_metadata(metadata, "test_data")
# data_path = "data/processed/coco-val-2017-500/metadata.json"
# data = load_metadata(data_path)
# unique_class, count_options = get_unique_classes_counts(data)

for item in data:
    print(item.keys())


