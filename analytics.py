from collections import Counter

import pandas as pd
import plotly.express as px


def plot_object_counts(detections):
    if not detections:
        return None

    counts = Counter([d["label"] for d in detections])
    df = pd.DataFrame(counts.items(), columns=["Object", "Count"]).sort_values("Count", ascending=False)

    fig = px.bar(df, x="Object", y="Count", title="Detected Objects Count", color="Count")
    return fig


def plot_confidence_dist(detections):
    if not detections:
        return None

    df = pd.DataFrame(detections)
    fig = px.histogram(df, x="confidence", nbins=10, title="Confidence Distribution")
    return fig
