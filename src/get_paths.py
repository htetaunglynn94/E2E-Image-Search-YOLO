from src.config import load_config

config = load_config()

def load_paths():
    imgs_path = config["paths"]["images"]
    metadata = config["paths"]["metadata"]
    return {"images_paths": imgs_path, "metadata_path": metadata}

def load_extensions():
    return config["data"]["image_extensions"]