# Dataset Registry Service
ACTIVE_DATASET = None

def set_active_dataset(name: str):
    """
    Sets the global active dataset filename.
    """
    global ACTIVE_DATASET
    ACTIVE_DATASET = name

def get_active_dataset() -> str:
    """
    Returns the currently active dataset filename.
    """
    return ACTIVE_DATASET
