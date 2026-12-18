from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt


def moving_average(values, window):
    values = np.asarray(values, dtype=float)
    if values.ndim != 1 or not values.size:
        raise ValueError('Нужен непустой одномерный массив')
    if isinstance(window, (bool, np.bool_)) or not isinstance(window, (int, np.integer)) or not 1 <= window <= len(values) or window % 2 == 0:
        raise ValueError('Размер окна должен быть нечётным целым числом от 1 до длины массива')
    averages = []
    for start in range(values.size - window + 1):
        segment = values[start:start + window]
        averages.append(np.mean(segment))
    return np.array(averages)


def main():
    root = Path(__file__).resolve().parent
    data = np.loadtxt(root / 'data/sensor_data.txt')
    clean = np.loadtxt(root / 'data/clean_signal.txt')
    t = data[:, 0]
    y = data[:, 1]
    dt = np.mean(np.diff(t))
    print(f'Измерений: {len(t)}; форма: {data.shape}; время: {t[0]} — {t[-1]} с')
    print(f'Шаг: {dt:g} с; частота: {1/dt:g} Гц')
    assert np.allclose(t, clean[:,0])
    out = root / 'results'
    out.mkdir(exist_ok=True)
    mask = (t >= 0) & (t <= 2)
    plt.figure(figsize=(11, 5))
    plt.plot(t[mask], y[mask], alpha=.35, label='Исходный сигнал')
    for w in (5,21,51):
        sm = moving_average(y,w)
        k = w//2
        ts = t[k:k + len(sm)]
        ref = clean[k:k + len(sm), 1]
        mask = (ts >= 0) & (ts <= 2)
        plt.plot(ts[mask], sm[mask], label=f'Окно {w}')
        np.savetxt(out / f'smoothed_{w}.txt', np.column_stack((ts,sm)), fmt='%.6f', header='Время (с)\tСигнал', delimiter='\t')
        print(f'Окно {w}: RMSE={np.sqrt(np.mean((sm-ref)**2)):.6f}; максимум={sm.max():.6f}; максимум эталона={ref.max():.6f}')
    plt.xlabel('Время, с'); plt.ylabel('Сигнал, усл. ед.'); plt.grid(); plt.legend(); plt.xlim(0,2); plt.tight_layout(); plt.savefig(out/'smoothing.png'); plt.close()
    print('Окно 5 оставляет больше шума; окно 51 сильнее подавляет быстрые колебания и сглаживает пики. Окно 21 — промежуточный вариант.')

if __name__ == '__main__':
    main()
