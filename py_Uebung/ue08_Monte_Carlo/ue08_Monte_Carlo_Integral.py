import random

def f(x):
    y = x**2
    return y

def monte_carlo_integral_x2(samples=100000, von=0.0, bis=3.0):
    gesFlaeche = (bis-von) * (f(bis)-f(von))
    # print("Flaeche", gesFlaeche)
    treffer = 0
    for i in range(samples):
        x = random.uniform(von, bis)        # Zufallszahl in [0, 3]
        y = random.uniform(f(von), f(bis))  # Zufallszahl in [0, 9]
        if y <= f(x):  # Zufallspunkt auf oder unter dem Graphen?
            treffer +=1
    integral_estimate  = (treffer/samples) * gesFlaeche
    # print("Treffer", treffer)
    # print("Samples", samples)
    return integral_estimate

approx = monte_carlo_integral_x2(1000000, 0.0, 3.0)
print("Monte-Carlo-Approximation:", approx)
print("Exakter Wert wäre: 9.0")
