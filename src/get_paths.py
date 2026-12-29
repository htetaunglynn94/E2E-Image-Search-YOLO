from src.config import load_config

config = load_config()

def load_paths():
    imgs_path = config["paths"]["images"]
    metadata = config["paths"]["metadata"]
    metadata1 = config["paths"]["metadata1"]
    return {"images_paths": imgs_path, 
            "default_metadata_path": metadata, 
            "processed_metadata_path": metadata1}

def load_extensions():
    return config["data"]["image_extensions"]

