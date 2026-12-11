"""
Analiza danych - OSOBA B.

Zadanie: zaimplementowac ponizsze funkcje przy pomocy agenta AI.
Nie zmieniaj nazw funkcji ani kolejnosci argumentow - main.py
zaklada dokladnie taki interfejs.
"""

import pandas as pd
def srednie_hr(df):
    """Zwraca srednia wartosc tetna z kolumny 'HR (bpm)'.

    Args:
        df (pandas.DataFrame): dane zwrocone przez wczytaj_dane().

    Returns:
        float: srednie tetno w bpm.
    """
    # TODO: zaimplementuj obliczenie sredniej
    if df is None or df.empty or "HR (bpm)" not in df.columns:
        return float("nan")

    hr_series = pd.to_numeric(df["HR (bpm)"], errors="coerce").dropna()
    if hr_series.empty:
        return float("nan")

    return float(hr_series.mean())


def maks_hr(df):
    """Zwraca maksymalna wartosc tetna z kolumny 'HR (bpm)'.

    Args:
        df (pandas.DataFrame): dane zwrocone przez wczytaj_dane().

    Returns:
        float: maksymalne tetno w bpm.
    """
    # TODO: zaimplementuj znalezienie maksimum
    if df is None or df.empty or "HR (bpm)" not in df.columns:
        return float("nan")

    hr_series = pd.to_numeric(df["HR (bpm)"], errors="coerce").dropna()
    if hr_series.empty:
        return float("nan")

    return float(hr_series.max())