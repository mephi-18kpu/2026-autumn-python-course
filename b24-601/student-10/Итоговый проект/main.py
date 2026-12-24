"""Запуск чтения данных «Гиронавта» и сохранение графиков."""

# System imports
from pathlib import Path

# External imports
from matplotlib import pyplot as plt

# User imports
from app_config import AppConfig
from byte_source import BytesSource, FileSource
from controller import Controller
from decoder import GyronavtData, GyronavtDecoder

#############################################


def save_graphs(measurements: list[GyronavtData], path: Path) -> None:
    """Сохраняет графики трёх групп измерений в один PNG-файл.

    Args:
        measurements: Непустой список измерений в порядке получения.
        path: Путь к выходному PNG-файлу.
    """
    first_tick = measurements[0].time_ticks
    time_ticks = [(row.time_ticks - first_tick) % (2**32) for row in measurements]
    series = (
        ("Ускорение", "м/с²", [row.acc for row in measurements]),
        ("Угловая скорость", "°/с", [row.gyro for row in measurements]),
        ("Данные магнитометра", "нТл", [row.mag for row in measurements]),
    )

    path.parent.mkdir(parents=True, exist_ok=True)
    figure, axes = plt.subplots(3, 1, sharex=True, figsize=(9, 8), layout="constrained")

    try:
        for axis, (title, units, values) in zip(axes, series):
            axis.plot(time_ticks, [value.x for value in values], label="X")
            axis.plot(time_ticks, [value.y for value in values], label="Y")
            axis.plot(time_ticks, [value.z for value in values], label="Z")
            axis.set_title(title)
            axis.set_ylabel(units)
            axis.legend()
            axis.grid()

        axes[-1].set_xlabel("Время от первого измерения, тики")
        figure.savefig(path)
    finally:
        plt.close(figure)


def main() -> int:
    """Выбирает источник, читает измерения и сохраняет графики.

    Returns:
        Код завершения программы.
    """
    project_dir = Path(__file__).resolve().parent

    try:
        config = AppConfig.load(project_dir / "settings.json")
        source: BytesSource
        if config.source == "file":
            source = FileSource(project_dir / config.log_path)
        else:
            from com_port_source import ComPortSource

            source = ComPortSource(config.port, config.baudrate, config.timeout)

        controller = Controller(source, GyronavtDecoder(), config.max_packets)
        measurements = controller.run()
        print(f"Принято измерений: {len(measurements)} из {config.max_packets}.")

        if len(measurements) < config.max_packets:
            if config.source == "file":
                print("Достигнут конец файла.")
            else:
                print("Истёк тайм-аут ожидания байта из COM-порта.")

        if not measurements:
            print("В потоке нет корректных пакетов для построения графиков.")
            return 1

        graph_path = project_dir / config.output_dir / "measurements.png"
        save_graphs(measurements, graph_path)
    except (OSError, ValueError, ImportError) as error:
        print(f"Ошибка запуска или обработки данных: {error}")
        return 1

    print(f"Графики сохранены: {graph_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
