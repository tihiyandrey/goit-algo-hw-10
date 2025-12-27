import random
import numpy as np
import matplotlib.pyplot as plt

def f(x: float) -> float:
    return x ** 2

def monte_carlo_integral(f, a: float, b: float, n: int = 100_000, seed: int = 42):
    random.seed(seed)
    s = 0.0
    for _ in range(n):
        x = random.uniform(a, b)
        s += f(x)
    return (b - a) * (s / n)

def try_quad(f, a: float, b: float):
    try:
        import scipy.integrate as spi
        res, err = spi.quad(f, a, b)
        return res, err
    except ModuleNotFoundError:
        return None, None

def plot_function_area(f, a: float, b: float):
    x = np.linspace(a - 0.5, b + 0.5, 400)
    y = f(x)

    fig, ax = plt.subplots()
    ax.plot(x, y, "r", linewidth=2)

    ix = np.linspace(a, b, 200)
    iy = f(ix)
    ax.fill_between(ix, iy, color="gray", alpha=0.3)

    ax.set_xlim([x[0], x[-1]])
    ax.set_ylim([0, max(y) + 0.1])
    ax.set_xlabel("x")
    ax.set_ylabel("f(x)")
    ax.axvline(x=a, color="gray", linestyle="--")
    ax.axvline(x=b, color="gray", linestyle="--")
    ax.set_title(f"Інтегрування f(x)=x^2 від {a} до {b}")
    ax.grid(True)
    plt.show()

def main():
    a, b = 0, 2
    n = 200_000

    mc = monte_carlo_integral(f, a, b, n=n, seed=42)

    analytic = (b ** 3 - a ** 3) / 3

    quad_res, quad_err = try_quad(f, a, b)

    print(f"Метод Монте-Карло (n={n}): {mc}")
    print(f"Аналітичний результат: {analytic}")
    print(f"Абсолютна похибка (MC): {abs(mc - analytic)}")

    if quad_res is not None:
        print(f"\nSciPy quad результат: {quad_res}")
        print(f"Оцінка похибки quad: {quad_err}")
        print(f"Різниця MC vs quad: {abs(mc - quad_res)}")
    else:
        print("\nSciPy не встановлено.")

    plot_function_area(f, a, b)

if __name__ == "__main__":
    main()
