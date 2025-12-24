# Homework: PuLP optimization + Monte Carlo integral

## Task 1 — Production Optimization (PuLP)

We produce two drinks:
- Lemonade: needs Water=2, Sugar=1, LemonJuice=1
- Fruit Juice: needs FruitPuree=2, Water=1

Resources:
- Water 100, Sugar 50, LemonJuice 30, FruitPuree 40

Objective: maximize total produced drinks: Lemonade + FruitJuice.

### Result
PuLP solution:
- Lemonade = 30
- Fruit Juice = 20
- Total = 50

This is optimal because LemonJuice limits Lemonade to 30, and FruitPuree limits juice to 20, while Water is still sufficient.

---

## Task 2 — Definite Integral via Monte Carlo

Function: f(x) = x^2 on [0, 2].

### Monte Carlo method
We sample x ~ Uniform(a, b) and use:
Integral ≈ (b - a) * mean(f(x))

### Verification
Analytical integral:
∫0..2 x^2 dx = [x^3/3]0..2 = 8/3 ≈ 2.6666667

We compare Monte Carlo result to:
- analytical value (8/3)
- SciPy quad (if SciPy is installed)

### Conclusions
- Monte Carlo gives an approximate result that becomes more accurate with larger number of samples n.
- Error decreases as n increases (typical Monte Carlo behavior).
- quad() / analytical result is precise and is used as a reference to validate the Monte Carlo approximation.