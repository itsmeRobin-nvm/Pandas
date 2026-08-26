import flask as fl
import pandas as pd
from IPython.display import HTML

image_paths = [
    r"C:\Users\mca-l\Downloads\daemon\Python Pandas\Image1.jpg"
]

df = pd.DataFrame({
    "Name": ["Image1"],
    "Image": [f'<img src="{path}" width="100">' for path in image_paths]
})

def render_mixed_dataframe(df):
    return HTML(df.to_html(escape=False))

if __name__ == "__main__":
    render_mixed_dataframe(df)

