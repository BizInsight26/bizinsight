import json
import math
import numpy as np
import pandas as pd


def serialize_results(data):

    if isinstance(data, pd.DataFrame):
        return json.loads(
            data.to_json(
                orient="records",
                date_format="iso"
            )
        )

    if isinstance(data, dict):
        return {
            key: serialize_results(value)
            for key, value in data.items()
        }

    if isinstance(data, (list, tuple)):
        return [
            serialize_results(value)
            for value in data
        ]

    if data is pd.NA or data is pd.NaT:
        return None

    if isinstance(data, pd.Timestamp):
        return data.isoformat()

    if isinstance(data, np.generic):
        return serialize_results(data.item())

    if isinstance(data, float):
        return data if math.isfinite(data) else None

    return data