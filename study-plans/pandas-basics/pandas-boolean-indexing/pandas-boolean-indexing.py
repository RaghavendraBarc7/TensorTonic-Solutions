import pandas as pd

def boolean_filter(data: dict, column: str, threshold: float) -> dict:
    """
    Returns filtered_data as a dictionary of lists and count as an integer.
    """
    df = pd.DataFrame(data)
    filtered = df[df[column] > threshold]
    
    return {"filtered_data": filtered.to_dict("list"), "count": len(filtered)}
