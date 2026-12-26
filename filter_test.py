import json, os
from pathlib import Path

sample_metadata = [
    {
        "image_path": "data/raw/sample_images/image_001.jpg",
        "detections": [
            {"class": "backpack", "confidence": 0.94, "bbox": [72.5, 110.2, 245.8, 420.6], "count": 1},
            {"class": "apple", "confidence": 0.89, "bbox": [310.4, 245.1, 385.7, 322.8], "count": 2},
            {"class": "apple", "confidence": 0.82, "bbox": [402.3, 250.6, 476.9, 329.4], "count": 2},
            {"class": "orange", "confidence": 0.91, "bbox": [490.2, 260.3, 555.6, 326.7], "count": 1}
        ],
        "total_objects": 4,
        "unique_class": ["backpack", "apple", "orange"],
        "class_counts": {"backpack": 1, "apple": 2, "orange": 1}
    },
    {
        "image_path": "data/raw/sample_images/image_002.jpg",
        "detections": [
            {"class": "backpack", "confidence": 0.87, "bbox": [150.8, 95.4, 330.2, 445.7], "count": 2},
            {"class": "backpack", "confidence": 0.76, "bbox": [365.1, 120.8, 520.4, 430.3], "count": 2},
            {"class": "apple", "confidence": 0.93, "bbox": [245.6, 455.2, 310.7, 520.9], "count": 1}
        ],
        "total_objects": 3,
        "unique_class": ["backpack", "apple"],
        "class_counts": {"backpack": 2, "apple": 1}
    },
    {
        "image_path": "data/raw/sample_images/image_003.jpg",
        "detections": [
            {"class": "orange", "confidence": 0.96, "bbox": [80.3, 210.6, 155.9, 285.4], "count": 3},
            {"class": "orange", "confidence": 0.88, "bbox": [175.4, 205.2, 250.8, 281.6], "count": 3},
            {"class": "orange", "confidence": 0.84, "bbox": [270.1, 218.7, 344.5, 293.2], "count": 3},
            {"class": "apple", "confidence": 0.79, "bbox": [390.6, 220.4, 466.3, 297.8], "count": 1}
        ],
        "total_objects": 4,
        "unique_class": ["orange", "apple"],
        "class_counts": {"orange": 3, "apple": 1}
    },
    {
        "image_path": "data/raw/sample_images/image_004.jpg",
        "detections": [
            {"class": "backpack", "confidence": 0.92, "bbox": [210.5, 85.3, 440.8, 510.6], "count": 1}
        ],
        "total_objects": 1,
        "unique_class": ["backpack"],
        "class_counts": {"backpack": 1}
    },
    {
        "image_path": "data/raw/sample_images/image_005.jpg",
        "detections": [
            {"class": "apple", "confidence": 0.90, "bbox": [115.2, 180.5, 190.6, 258.9], "count": 3},
            {"class": "apple", "confidence": 0.86, "bbox": [205.4, 175.8, 280.1, 254.6], "count": 3},
            {"class": "apple", "confidence": 0.81, "bbox": [295.7, 190.2, 370.3, 267.5], "count": 3},
            {"class": "orange", "confidence": 0.88, "bbox": [410.9, 185.6, 486.2, 261.7], "count": 1}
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

session_state = {
        "metadata": None,
        "unique_classes": [],
        "count_opions": {},
        "search_params": {
            "search_mode": "Any of selected classes (OR)",
            "selected_classes": [],
            "thresholds": {}
        }
    }

session_state["metadata"] = sample_metadata
session_state["search_params"]["selected_classes"] = ["apple", "backpack"]
search_params = session_state["search_params"]


for item in session_state["metadata"]:
    # print(item["detections"])
    class_matches = {}
    search_params["thresholds"]["apple"] = 1      # assign default threshold
    search_params["thresholds"]["backpack"] = 3   # assign default threshold

    for cls in search_params["selected_classes"]:
        class_detections = [d for d in item["detections"] if d["class"] == cls]
        class_counts = len(class_detections)
        class_matches[cls] = False # default to False
        # threshold = [1, 3]
        threshold = search_params["thresholds"].get(cls, "None")
        print(search_params["thresholds"][cls])
        print(threshold)
        if threshold == "None":
            class_matches[cls] = (class_counts >= 1)
        else:
            class_matches[cls] = (class_counts >= 1 and class_counts <= int(threshold))
        print(class_matches)

