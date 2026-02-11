import numpy as np

def simple_kalman(measurements, R=1.0, Q=1e-5, init_x=None, init_P=1.0):
    """Filtro de Kalman 1D simple (modelo de posición constante).

    measurements: iterable de observaciones (floats)
    R: varianza del ruido de medición
    Q: varianza del proceso (ruido de proceso)
    """
    measurements = np.asarray(measurements, dtype=float)
    if measurements.size == 0:
        return np.array([])

    x = measurements[0] if init_x is None else float(init_x)
    P = float(init_P)
    estimates = []

    for z in measurements:
        P = P + Q
        K = P / (P + R)
        x = x + K * (z - x)
        P = (1 - K) * P
        estimates.append(x)

    return np.array(estimates)
