import pandas as pd
import os
from docx import Document

def convert_file(file_path):

    try:
        filename, ext = os.path.splitext(file_path)

        if ext.lower() == ".csv":
            df = pd.read_csv(file_path)
            output = filename + ".xlsx"
            df.to_excel(output, index=False)
            return f"Converted to: {output}"

        elif ext.lower() == ".xlsx":
            df = pd.read_excel(file_path)
            output = filename + ".csv"
            df.to_csv(output, index=False)
            return f"Converted to: {output}"

        elif ext.lower() == ".docx":
            doc = Document(file_path)
            text = "\n".join([p.text for p in doc.paragraphs])

            output = filename + ".txt"

            with open(output, "w", encoding="utf-8") as f:
                f.write(text)

            return f"Converted to: {output}"

        else:
            return "Unsupported file"

    except Exception as e:
        return f"Error: {str(e)}"