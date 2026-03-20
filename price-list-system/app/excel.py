import pandas as pd
from io import BytesIO
from app.storage import save_file


def generate_excel(data, file_name="price_list"):
    df = pd.DataFrame(data)

    output = BytesIO()
    df.to_excel(output, index=False, engine="openpyxl")
    output.seek(0)

    file_bytes = output.read()

    file_path = save_file(file_bytes, file_name)

    return file_path