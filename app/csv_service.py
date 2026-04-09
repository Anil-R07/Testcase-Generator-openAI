import pandas as pd

def text_to_csv(text_output: str, file_name="test_cases.csv"):
    rows = []

    for line in text_output.split("\n"):
        if "|" in line:
            cols = [col.strip() for col in line.split("|")]
            rows.append(cols)

    df = pd.DataFrame(rows[1:], columns=rows[0])
    df.to_csv(file_name, index=False)

    return file_name