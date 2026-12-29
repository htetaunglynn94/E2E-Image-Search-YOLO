from ultralytics import YOLO
from pathlib import Path
from src.config import load_config
import torch
from PIL import Image
# import numpy as np

class YOLOv11Inference:
    def __init__(self, model_name):
        self.model = YOLO(model_name)
        self.device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
        self.model.to(self.device)

        # Load configurations from default.yaml file
        config = load_config()
        self.conf_threshold = config["model"]["conf_threshold"]
        self.extensions = config["data"]["image_extensions"]
        

    def process_image(self, img_path):
        results = self.model.predict(
            source=img_path, # input image path
            conf=self.conf_threshold, # confidence threshold
            device=self.device) # specify processing device

        # A dictionary that stores the total number of detected objects for each class.
        class_counts = {}
        # Example: {'class': 'person', 'confidence':0.3, 'bbox':[10, 20, 100, 200], 'count':1}
        
        # A list that stores detailed information about each detected object.
        detections = []
        # Example:
        # [{'class': 'person', 'confidence':0.3, 'bbox':[10, 20, 100, 200], 'count':1},
        #  {'class': 'banana', 'confidence':0.3, 'bbox':[50, 31, 120, 225], 'count':1}]

        # Each result represents the detection results for one input image
        for result in results:

            # Each box represents one detected object
            for box in result.boxes: 

                # Extract detected object informations
                cls = result.names[int(box.cls)] # extract class name
                conf = float(box.conf) # extract confidence score
                bbox = box.xyxy[0].tolist() # extract bounding-box coordinates

                # Store detection information into the dictionary
                detections.append({
                    'class': cls, # append class name
                    'confidence': conf, # append confidence score
                    'bbox': bbox, # append bounding-box coordinates
                    'count': 1 # later will be updated
                })
                
                # Find the key in 'cls', if not existed yet, 0 and add 1.
                class_counts[cls] = class_counts.get(cls, 0) + 1 
                # Example:
                # If class_counts.get("person", 0) -> class_counts = {'person':1}
                # 2nd time -> class_counts = {'person':2}
                
        # NOTE: 
        # int(box.cls) → Returns the class ID of the detected object as integer.
        # result.names → A dictionary mapping class IDs to their corresponding class names.
        # box.conf → Returns the model's confidence score for the detected object.
        # box.xyxy → Retrieves the bounding box coordinates putting into a list

        for detect in detections:
            detect['count'] = class_counts[detect['class']]
            # Example: 
            # detections = [{'class': 'person', 'confidence':0.3, 'bbox':[50, 31, 120, 225], 'count':2}]
        
        # Return metadata
        return {
            'image_path': str(img_path),
            'detections': detections,
            'total_objects': len(detections),
            'unique_classes': list(class_counts.keys()), # ['person','banana',...]
            'class_counts': class_counts # {'person':2, 'banana':1, ...}
        }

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
                metadata.append(self.process_image(img_path)) # predict and append data
            

            except Exception as e:
                print(f"Error during processing {img_path}: {str(e)}")
                # Other images are remaining, operation won't break
                continue

            except Exception as e:
                print(f"Error during processing {img_path}: {str(e)}")
                # Other images are remaining, operation won't break
                continue

        return metadata

    def process_uploaded_imgs(self, uploaded_imgs):
        metadata = []

        for uploaded_img in uploaded_imgs:
            try:
                img = Image.open(uploaded_img).convert('RGB')

                results = self.model.predict(
                    source=img,
                    conf=self.conf_threshold,
                    device=self.device
                )

                class_counts = {}
                detections = []

                for result in results:
                    for box in result.boxes:

                        cls = result.names[int(box.cls)]
                        conf = float(box.conf)
                        bbox = box.xyxy[0].tolist()

                        detections.append({
                            'class': cls,
                            'confidence': conf,
                            'bbox': bbox,
                            'count': 1
                        })

                        class_counts[cls] = class_counts.get(cls, 0) + 1

                for detect in detections:
                    detect['count'] = class_counts[detect['class']]

                metadata.append({
                    'image_name': uploaded_img.name,
                    'detections': detections,
                    'total_objects': len(detections),
                    'unique_classes': list(class_counts.keys()),
                    'class_counts': class_counts
                })

            except Exception as e:
                print(f"Error processing {uploaded_img.name}: {str(e)}")
                continue

        return metadata