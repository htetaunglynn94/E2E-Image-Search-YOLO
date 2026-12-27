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

session_state = {
        "metadata": None,
        "unique_classes": [],
        "count_opions": {},
        "search_results": [],
        "search_params": {
            "search_mode": "Any of selected classes (OR)",
            "selected_classes": [],
            "thresholds": {}
        }
    }

search_params = session_state["search_params"]
session_state["metadata"] = sample_metadata

# Manual selected inputs
search_params["selected_classes"] = ["apple", "backpack"] # classes
search_params["search_mode"] = "Any of selected classes (OR)" # search mode

results = []
for item in session_state["metadata"]:
    # print(item["detections"])
    class_matches = {}

    # Manual selected thresholds
    search_params["thresholds"]["apple"] = 1 
    search_params["thresholds"]["backpack"] = 1 

    # print(f"Manual selected thresholds: {search_params['thresholds']}")

    for cls in search_params["selected_classes"]:
        # If the manual selected class is equal to the class in a metadata:
        class_detections = [d for d in item["detections"] if d["class"] == cls]
        class_counts = len(class_detections) # detected class counts
        # print(f"Classes in metadata: ({cls}: {class_counts})")
        class_matches[cls] = False # default to False
        threshold = search_params["thresholds"].get(cls, "None")
        # Match the existance of classes in metadata and manual selection
        if threshold == "None":
            class_matches[cls] = (class_counts >= 1) # Any counts are available
        else:
            class_matches[cls] = (1 <= class_counts <= int(threshold)) # calls counts must ve less than max counts
    print(class_matches)
    

    if search_params["search_mode"] == "Any of selected classes (OR)":
        # Work only one of them existed (True).
        matches = any(class_matches.values())

    # Any of selected classes (AND) mode
    else:
        # Work only all of them existed (True).
        matches = all(class_matches.values())
    print(matches)

    if matches:
        # print(item)
        results.append(item)

print(results)
session_state["search_results"] = results
print(session_state["search_results"])
print("-"*50)
    

