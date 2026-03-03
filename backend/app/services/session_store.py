# GLOBAL DATASET MEMORY

CURRENT_DATASET = {
    "path": None
}


def set_dataset(path: str):
    CURRENT_DATASET["path"] = path


def get_dataset():
    return CURRENT_DATASET.get("path")
