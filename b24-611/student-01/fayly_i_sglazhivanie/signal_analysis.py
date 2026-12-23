"""Чтение измерений датчика, скользящее среднее и сравнение с чистым сигналом."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

RAZMERy_OKON = (5, 21, 51)


def skolzyashchee_srednee(znacheniya: np.ndarray, okno: int) -> np.ndarray:
    """Вычислить центрированное скользящее среднее по полным окнам."""
    massiv = np.asarray(znacheniya, dtype=float)
    if massiv.ndim != 1 or massiv.size == 0:
        raise ValueError("Ожидается непустой одномерный массив измерений")

    if isinstance(okno, bool) or not isinstance(okno, int):
        raise ValueError("Размер окна должен быть целым числом")

    if okno < 1 or okno > massiv.size or okno % 2 == 0:
        raise ValueError(
            f"Размер окна должен быть нечётным числом от 1 до {massiv.size}"
        )

    kolichestvo_okon = massiv.size - okno + 1
    rezultat = np.empty(kolichestvo_okon, dtype=float)

    for nachalo in range(kolichestvo_okon):
        srez = massiv[nachalo : nachalo + okno]
        rezultat[nachalo] = np.mean(srez)

    return rezultat


def main() -> None:
    """Выполнить загрузку, сглаживание, сохранение и сравнение сигналов."""
    katalog_temy = Path(__file__).resolve().parent
    put_dannykh = katalog_temy / "data" / "sensor_data.txt"
    put_chistogo = katalog_temy / "data" / "clean_signal.txt"
    katalog_rezultatov = katalog_temy / "results"
    katalog_rezultatov.mkdir(parents=True, exist_ok=True)

    tablica = np.loadtxt(put_dannykh, encoding="utf-8", ndmin=2)
    if tablica.ndim != 2 or tablica.shape[1] != 2 or tablica.shape[0] == 0:
        raise ValueError("Ожидается непустая таблица с двумя столбцами")

    vremya = tablica[:, 0]
    pokazaniya = tablica[:, 1]

    shagi_vremeni = np.diff(vremya)
    shag_dt = float(np.mean(shagi_vremeni))
    chastota_hz = 1.0 / shag_dt

    print(f"Количество измерений: {tablica.shape[0]}")
    print(f"Форма таблицы: {tablica.shape}")
    print(f"Время: от {vremya[0]:.6f} до {vremya[-1]:.6f} с")
    print(f"Шаг времени: {shag_dt:.6f} с (~{chastota_hz:.1f} Гц)")

    chistaya_tablica = np.loadtxt(put_chistogo, encoding="utf-8", ndmin=2)
    vremya_chistoe = chistaya_tablica[:, 0]
    signal_chistyy = chistaya_tablica[:, 1]

    sglazhennye = {}
    for okno in RAZMERy_OKON:
        sglazhennyy_signal = skolzyashchee_srednee(pokazaniya, okno)
        polovina_okna = (okno - 1) // 2
        vremya_okna = vremya[polovina_okna : vremya.size - polovina_okna]

        sglazhennye[okno] = (vremya_okna, sglazhennyy_signal)

        put_vykhoda = katalog_rezultatov / f"smoothed_{okno}.txt"
        np.savetxt(
            put_vykhoda,
            np.column_stack((vremya_okna, sglazhennyy_signal)),
            fmt="%.6f",
            delimiter="\t",
            header="Время (с)\tСглаженное показание (усл. ед.)",
            encoding="utf-8",
        )

        # Сравнение с опорным чистым сигналом на тех же временных позициях
        if np.allclose(vremya_okna, vremya_chistoe[polovina_okna : vremya.size - polovina_okna], atol=1e-9):
            opora = signal_chistyy[polovina_okna : vremya.size - polovina_okna]
        else:
            opora = np.interp(vremya_okna, vremya_chistoe, signal_chistyy)

        nevyazka = sglazhennyy_signal - opora
        rmse = float(np.sqrt(np.mean(nevyazka**2)))
        mae = float(np.mean(np.abs(nevyazka)))
        maks_otklonenie = float(np.max(np.abs(nevyazka)))
        otnoshenie_pikov = float(np.max(np.abs(sglazhennyy_signal)) / np.max(np.abs(opora)))

        print(
            f"Окно {okno}: RMSE={rmse:.4f}, MAE={mae:.4f}, "
            f"max|err|={maks_otklonenie:.4f}, peak_ratio={otnoshenie_pikov:.3f}"
        )

    fig, ax = plt.subplots(figsize=(11, 5.5))

    maska_ishodnaya = (vremya >= 0.0) & (vremya <= 2.0)
    ax.plot(
        vremya[maska_ishodnaya],
        pokazaniya[maska_ishodnaya],
        label="Исходный сигнал",
        color="gray",
        alpha=0.45,
        linewidth=1.0,
    )

    for okno in RAZMERy_OKON:
        vremya_okna, sglazhennyy_signal = sglazhennye[okno]
        maska_okna = (vremya_okna >= 0.0) & (vremya_okna <= 2.0)
        ax.plot(
            vremya_okna[maska_okna],
            sglazhennyy_signal[maska_okna],
            label=f"Окно {okno}",
            linewidth=1.6,
        )

    ax.set_title("Сглаживание сигнала скользящим средним (0–2 с)")
    ax.set_xlabel("Время, с")
    ax.set_ylabel("Показание датчика, усл. ед.")
    ax.grid(True)
    ax.legend()
    fig.tight_layout()

    put_grafika = katalog_rezultatov / "smoothing.png"
    fig.savefig(put_grafika, dpi=150)
    plt.close(fig)
    print(f"График сохранён: {put_grafika}")


if __name__ == "__main__":
    main()
