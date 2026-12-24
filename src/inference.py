from ultralytics import YOLO
from pathlib import Path
from src.config import load_config
# import torch
# from PIL import Image
# import numpy as np

class YOLOv11Inference:
    def __init__(self, model_name, device='cuda'):
        self.model = YOLO(model_name)
        self.device = device
        self.model.to(self.device)

        # Load configurations from default.yaml file
        config = load_config()
        self.conf_threshold = config["model"]["conf_threshold"]
        self.extensions = config["data"]["image_extension"]
        

    def process_image(self, img_path):
        results = self.model.predict(
            source=img_path,
            conf=self.conf_threshold,
            device=self.device)

        # Process result
        detections = []
        class_counts = {}

        # Each result represents the detection results for one input image
        for result in result:
            # Each box represents one detected object
            for box in result.boxes: 
                cls = result.names[int(box.cls)]
                conf = float(box.conf)
                bbox = box.xyxy[0].tolist()
                detections.append({
                    'class': cls,
                    'confidence': conf,
                    'bbox': bbox,
                    'count': 1 # later will be updated
                })
                
                # Find the key in 'cls', if not existed yet, 0 and add 1.
                class_counts[cls] = class_counts.get(cls, 0) + 1 
        # NOTE: 
        # int(box.cls) → Returns the class ID of the detected object as integer.
        # result.names → A dictionary mapping class IDs to their corresponding class names.
        # box.conf → Returns the model's confidence score for the detected object.
        # box.xyxy → Retrieves the bounding box coordinates putting into a list
        for detection in detections:
            detection['count'] = class_counts[detection['class']]
            

    def process_directory(self, directory):
        metadata = []
        patterns = [f"*{ext}" for ext in self.extensions]
        img_paths = []
        for pattern in patterns:
            # Converts the directory path into a Path object.
            # Searches the specified directory for files matching the given pattern.
            img_paths.extend(Path(directory).glob(pattern))

        for img_path in img_paths:
            try:
                metadata.extend(self.process_image(img_path))

            except Exception as e:
                print(f"Error during processing {img_path}: {str(e)}")
                # Other images are remaining, operation won't break
                continue
            