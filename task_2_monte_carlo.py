import numpy as np
import matplotlib.pyplot as plt


def f(x: np.ndarray) -> np.ndarray:
    return x ** 2


def monte_carlo_integral(func, a: float, b: float, n: int = 100_000) -> float:
    """
    Monte Carlo integral via mean value:
    Integral ≈ (b - a) * average(f(x)), where x ~ Uniform(a, b)
    """
    x = np.random.uniform(a, b, size=n)
    return (b - a) * np.mean(func(x))


def quad_integral(func, a: float, b: float):
    """
    SciPy quad (if SciPy installed). Returns (result, error).
    """
    import scipy.integrate as spi  # will raise ImportError if SciPy not installed
    return spi.quad(lambda t: float(func(np.array([t]))[0]), a, b)


def plot_area(func, a: float, b: float):
    x = np.linspace(a - 0.5, b + 0.5, 400)
    y = func(x)

    fig, ax = plt.subplots()
    ax.plot(x, y, linewidth=2)

    ix = np.linspace(a, b, 200)
    iy = func(ix)
    ax.fill_between(ix, iy, alpha=0.3)

    ax.axvline(x=a, linestyle="--")
    ax.axvline(x=b, linestyle="--")
    ax.set_xlabel("x")
    ax.set_ylabel("f(x)")
    ax.set_title(f"Інтегрування f(x)=x^2 від {a} до {b}")
    ax.grid(True)
    plt.show()


if __name__ == "__main__":
    a, b = 0.0, 2.0
    n = 200_000

    plot_area(f, a, b)

    mc = monte_carlo_integral(f, a, b, n=n)
    print(f"Monte Carlo (n={n}): {mc}")

    # Analytical result for ∫0..2 x^2 dx = [x^3/3]0..2 = 8/3
    analytic = 8 / 3
    print("Analytical:", analytic)
    print("Absolute error:", abs(mc - analytic))

    # Optional: SciPy quad check
    try:
        quad_res, quad_err = quad_integral(f, a, b)
        print("quad:", quad_res, "| quad error estimate:", quad_err)
        print("MC vs quad abs diff:", abs(mc - quad_res))
    except ImportError:
        print("SciPy is not installed. Skipping quad() check.")