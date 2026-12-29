####### DEVICE AVAILABILITY TEST #######
# import torch
# print("CUDA available:", torch.cuda.is_available())

####### METADATA SAVEING TEST #######
from src.utils import save_metadata, load_metadata, get_unique_classes_counts
from pathlib import Path
import json
import torch
from src.get_paths import load_paths

# Sample metadata
sample_metadata = [
    {
        "image_path": "data/raw/sample_images/image_001.jpg",
        "detections": [
            {"class": "backpack", "confidence": 0.3, "bbox": [72.5, 110.2, 245.8, 420.6], "count": 1},
            {"class": "apple", "confidence": 0.3, "bbox": [310.4, 245.1, 385.7, 322.8], "count": 2},
            {"class": "apple", "confidence": 0.3, "bbox": [402.3, 250.6, 476.9, 329.4], "count": 2},
            {"class": "orange", "confidence": 0.3, "bbox": [490.2, 260.3, 555.6, 326.7], "count": 1}
        ],
        "total_objects": 4,
        "unique_class": ["backpack", "apple", "orange"],
        "class_counts": {"backpack": 1, "apple": 2, "orange": 1}
    },
    {
        "image_path": "data/raw/sample_images/image_002.jpg",
        "detections": [
            {"class": "backpack", "confidence": 0.3, "bbox": [150.8, 95.4, 330.2, 445.7], "count": 2},
            {"class": "backpack", "confidence": 0.3, "bbox": [365.1, 120.8, 520.4, 430.3], "count": 2},
            {"class": "apple", "confidence": 0.3, "bbox": [245.6, 455.2, 310.7, 520.9], "count": 1}
        ],
        "total_objects": 3,
        "unique_class": ["backpack", "apple"],
        "class_counts": {"backpack": 2, "apple": 1}
    },
    {
        "image_path": "data/raw/sample_images/image_003.jpg",
        "detections": [
            {"class": "orange", "confidence": 0.3, "bbox": [80.3, 210.6, 155.9, 285.4], "count": 3},
            {"class": "orange", "confidence": 0.3, "bbox": [175.4, 205.2, 250.8, 281.6], "count": 3},
            {"class": "orange", "confidence": 0.3, "bbox": [270.1, 218.7, 344.5, 293.2], "count": 3},
            {"class": "apple", "confidence": 0.3, "bbox": [390.6, 220.4, 466.3, 297.8], "count": 1}
        ],
        "total_objects": 4,
        "unique_class": ["orange", "apple"],
        "class_counts": {"orange": 3, "apple": 1}
    },
    {
        "image_path": "data/raw/sample_images/image_004.jpg",
        "detections": [
            {"class": "backpack", "confidence": 0.3, "bbox": [210.5, 85.3, 440.8, 510.6], "count": 1}
        ],
        "total_objects": 1,
        "unique_class": ["backpack"],
        "class_counts": {"backpack": 1}
    },
    {
        "image_path": "data/raw/sample_images/image_005.jpg",
        "detections": [
            {"class": "apple", "confidence": 0.3, "bbox": [115.2, 180.5, 190.6, 258.9], "count": 3},
            {"class": "apple", "confidence": 0.3, "bbox": [205.4, 175.8, 280.1, 254.6], "count": 3},
            {"class": "apple", "confidence": 0.3, "bbox": [295.7, 190.2, 370.3, 267.5], "count": 3},
            {"class": "orange", "confidence": 0.3, "bbox": [410.9, 185.6, 486.2, 261.7], "count": 1}
        ],
        "total_objects": 4,
        "unique_class": ["apple", "orange"],
        "class_counts": {"apple": 3, "orange": 1}
    },
    {
        "image_path": "data/raw/sample_images/image_006.jpg",
        "detections": [],
        "total_objects": 0,
        "unique_class": [],
        "class_counts": {}
    }
]

# data_path = save_metadata(metadata, "test_data")
# data_path = "data/processed/coco-val-2017-500/metadata.json"
# data = load_metadata(data_path)
# unique_class, count_options = get_unique_classes_counts(sample_metadata)


# Device test
# device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
# print(device)

config = load_paths()
raw_path = Path(config["metadata_path"])
processed_path = raw_path.parent.parent / "metadata" 
processed_path.mkdir(parents=True, exist_ok=True)

