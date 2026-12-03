import random
import numpy as np
import matplotlib.pyplot as plt

def f(x):
    y = x**2
    return y

def monte_carlo_integral_x2(samples=100000, von=0.0, bis=3.0):
    gesFlaeche = (bis-von) * (f(bis)-f(von))
    # print("Flaeche", gesFlaeche)
    treffer = 0
    xs = []  # Liste für die Samples
    ys = []
    for i in range(samples):
        x = random.uniform(von, bis)        # Zufallszahl in [0, 3]
        y = random.uniform(f(von), f(bis))  # Zufallszahl in [0, 9]
        xs.append(x)
        ys.append(y)
        if y <= f(x):  # Zufallspunkt auf oder unter dem Graphen?
            treffer += 1
    integral_estimate  = (treffer/samples) * gesFlaeche
    # print("Treffer", treffer)
    # print("Samples", samples)
    return integral_estimate, xs, ys

# -----------------------------
# Visualisierung
# -----------------------------
def visualize():
    samples = 2000
    estimate, xs, ys = monte_carlo_integral_x2(samples)

    # Plot erstellen
    plt.figure(figsize=(8, 6))

    # Zufallspunkte
    plt.scatter(xs, ys, s=10, alpha=0.3, label="Zufallspunkte")

    # Exakte Funktion
    x_curve = np.linspace(0, 3, 300)
    y_curve = x_curve**2
    plt.plot(x_curve, y_curve, lw=2, label="f(x) = x² (exakt)")

    plt.title(f"Monte-Carlo-Approximation: ∫₀³ x² dx ≈ {estimate:.4f}")
    plt.xlabel("x")
    plt.ylabel("f(x)")
    plt.grid(True)
    plt.legend()
    plt.show()


if __name__ == "__main__":
    visualize()

    # Ausgabe in der Konsole
    approx, _, _ = m
