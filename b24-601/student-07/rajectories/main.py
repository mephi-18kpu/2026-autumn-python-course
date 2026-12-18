from math import pi
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from trajectories import LinearTrajectoryFactory,EllipticTrajectoryFactory,HyperbolicTrajectoryFactory


def plot_trajectory(trajectory,start,end,label):
    xs, ys = [], []
    for t in np.linspace(start, end, 500):
        point = trajectory(float(t))
        xs.append(point.x)
        ys.append(point.y)
    plt.plot(xs, ys, label=label)


def main():
    plt.figure(figsize=(8, 6))
    for factory,start,end,label in [(LinearTrajectoryFactory(),-5,5,'Прямая'),(EllipticTrajectoryFactory(),0,2*pi,'Эллипс'),(HyperbolicTrajectoryFactory(),-1.5,1.5,'Гипербола')]:
        print(label)
        plot_trajectory(factory.from_console(),start,end,label)
    plt.xlabel('X'); plt.ylabel('Y'); plt.axis('equal'); plt.grid(); plt.legend(); plt.tight_layout()
    out=Path(__file__).resolve().parent/'results'; out.mkdir(exist_ok=True)
    plt.savefig(out/'trajectories.png'); plt.close()

if __name__=='__main__': main()
