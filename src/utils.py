import json
from pathlib import Path
from src.get_paths import load_paths
import streamlit as st


def ensure_processed_dir(raw_path):
    config = load_paths()
    raw_path = Path(config["metadata_path"])
    processed_path = raw_path.parent.parent / "metadata" 
    # Example:st
    # processed_path = src/default/{raw_path}
    processed_path.mkdir(parents=True, exist_ok=True) # create the above directory
    return processed_path


def save_metadata(metadata, raw_path):
    processed_path = ensure_processed_dir(raw_path)
    # JSON data will be saved @ src/processed/{raw_path}/metadata.json
    output_path = processed_path / "metadata.json" 
    with open(output_path, 'w') as f:
        json.dump(metadata, f)

    return output_path

def save_metadata1(metadata):
    # Create processed directory
    processed_path = Path("data/processed")
    processed_path.mkdir(parents=True, exist_ok=True)

    # Save metadata as JSON
    output_path = processed_path / "metadata.json"

    with open(output_path, "w") as f:
        json.dump(metadata, f, indent=4)

    return output_path

def load_metadata(mdata_path): # processed/test_data/metadata.json
    mdata_path = Path(mdata_path) # processed/test_data/metadata.json
    
    if not mdata_path.exists():
        raise FileNotFoundError(f"Metadata not found at {mdata_path}.")
        # processed_path = mdata_path.parent.parent / mdata_path.parent / mdata_path.name
        # print(processed_path)
        # # NOTE:
        # # mdata_path.parent --> processed/test_data
        # # mdata_path.parent.parent --> processed
        # # mdata_path.name --> metadata.json
        # # final path --> ./processed/test_data/metadata.json

        # if processed_path.exists():
        #     mdata_path = processed_path
        #     return mdata_path
        
        # else:
            # raise FileNotFoundError(f"Metadata not found at {mdata_path}.")

    with open(mdata_path, 'r') as f:
        return json.load(f)

def get_unique_classes_counts(metadata):
    unique_classes = set()
    count_options = {}
    
    for item in metadata:
        for cls in item['detections']:
            unique_classes.add(cls['class'])
            if cls['class'] not in count_options:
                count_options[cls['class']] = set() # create empty set

            # Add new count to a set()
            count_options[cls['class']].add(cls['count']) # add all counts by itself


    
    unique_classes = sorted(unique_classes) # Sort values in set

    # Sort each values in each class
    for cls in count_options:
        count_options[cls] = sorted(count_options[cls]) # return as a list holding elements like
        # {'person': [1, 2, 3], 'car': [1, 2], 'dog': [1, 3]}
        

    return unique_classes, count_options

                

       

        
        




