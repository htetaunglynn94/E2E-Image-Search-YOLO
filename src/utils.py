import json
from pathlib import Path


def ensure_processed_dir(raw_path):
    raw_path = Path(raw_path)
    processed_path = raw_path.parent.parent / "processed" / raw_path.name
    print(processed_path)
    # Example:
    # processed_path = src/processed/{raw_path}
    processed_path.mkdir(parents=True, exist_ok=True) # create the above directory
    return processed_path


def save_metadata(metadata, raw_path):
    processed_path = ensure_processed_dir(raw_path)
    # JSON data will be saved @ src/processed/{raw_path}/metadata.json
    output_path = processed_path / "metadata.json" 
    with open(output_path, 'w') as f:
        json.dump(metadata, f)

    return output_path


