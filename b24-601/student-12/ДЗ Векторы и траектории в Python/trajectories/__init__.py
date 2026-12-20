# Так в main.py можно импортировать классы прямо из trajectories.
from .base import Trajectory, TrajectoryFactory
from .linear import LinearTrajectory, LinearTrajectoryFactory
from .elliptic import EllipticTrajectory, EllipticTrajectoryFactory
from .hyperbolic import HyperbolicTrajectory, HyperbolicTrajectoryFactory
