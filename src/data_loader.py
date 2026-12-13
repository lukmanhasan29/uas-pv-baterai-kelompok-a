import pandas as pd

def muat_data(path, kolom_waktu):
    """Baca CSV dan jadikan kolom waktu (UTC) sebagai indeks."""
    df = pd.read_csv(path)
    df[kolom_waktu] = pd.to_datetime(df[kolom_waktu], utc=True)
    return df.set_index(kolom_waktu).sort_index()
