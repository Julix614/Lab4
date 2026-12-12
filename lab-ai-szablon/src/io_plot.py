"""
Wczytywanie danych i wizualizacja - OSOBA A.

Zadanie: zaimplementowac ponizsze funkcje przy pomocy agenta AI.
Nie zmieniaj nazw funkcji ani kolejnosci argumentow - main.py
zaklada dokladnie taki interfejs.
"""

from pathlib import Path
import pandas as pd
import matplotlib

matplotlib.use("Agg")  # zapis do pliku bez okna graficznego
import matplotlib.pyplot as plt  # noqa: E402


def wczytaj_dane(sciezka):
    """Wczytuje dane z pliku CSV, stosuje uzgodnione czyszczenie i zwraca DataFrame."""
    df = pd.read_csv(sciezka)[["czas (s)", "HR (bpm)"]].copy()

    df["czas (s)"] = pd.to_numeric(df["czas (s)"], errors="coerce")
    df["HR (bpm)"] = pd.to_numeric(df["HR (bpm)"], errors="coerce")

    # Zakres kontrolny HR (reguła dydaktyczna 30-220 bpm): wartości poza zakresem -> NaN
    poza_zakresem = (df["HR (bpm)"] < 30) | (df["HR (bpm)"] > 220)
    df.loc[poza_zakresem, "HR (bpm)"] = float("nan")

    # Jeśli w parze ustalicie usuwanie powtórzonego czasu (np. zachowanie pierwszego wpisu):
    # df = df.drop_duplicates(subset=["czas (s)"], keep="first")

    return df.reset_index(drop=True)


def rysuj_wykres(df, plik_wyjsciowy):
    """Rysuje przebieg HR w czasie i zapisuje wykres do pliku PNG.

    Wykres powinien miec opisane osie oraz tytul.

    Args:
        df (pandas.DataFrame): dane zwrocone przez wczytaj_dane().
        plik_wyjsciowy (str): nazwa pliku PNG do zapisania.

    Returns:
        str: sciezka zapisanego pliku (ta sama, co plik_wyjsciowy).
    """
    sciezka_out = Path(plik_wyjsciowy)
    if sciezka_out.parent and str(sciezka_out.parent) != ".":
        sciezka_out.parent.mkdir(parents=True, exist_ok=True)

    fig, ax = plt.subplots()

    if not df.empty and {"czas (s)", "HR (bpm)"}.issubset(df.columns):
        ax.plot(df["czas (s)"], df["HR (bpm)"], marker="o", linewidth=1.5)

    ax.set_title("Przebieg tetna (HR) w czasie")
    ax.set_xlabel("czas (s)")
    ax.set_ylabel("HR (bpm)")
    ax.grid(True, linestyle="--", alpha=0.5)

    fig.tight_layout()
    fig.savefig(sciezka_out, format="png")
    plt.close(fig)

    return plik_wyjsciowy
