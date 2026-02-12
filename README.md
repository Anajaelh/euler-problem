# euler-problem
# Método de Separación de Variables vs Método de Euler

## 📌 Problema

Elegí la ecuación diferencial:

dy/dt = -3y

con condición inicial y(0) = 2.

Esta ecuación representa un proceso de decaimiento exponencial.

---

## 🧠 Solución Analítica

Primero resolví la ecuación usando separación de variables.

Separé las variables:

(1/y) dy = -3 dt

Luego integré ambos lados y obtuve:

y(t) = 2e^{-3t}

Esta es la solución exacta.

---

## 💻 Método de Euler

Después programé el método de Euler para aproximar la solución en el intervalo:

t ∈ [0,1]

con paso h = 0.2.

Euler usa la pendiente actual para calcular el siguiente valor:

y(n+1) = y(n) + h f(tn, yn)

---

## 📊 Resultado

Al comparar ambas soluciones en la gráfica, se puede ver que Euler se aproxima bastante bien, pero no es exacto. Si el paso h fuera más pequeño, la aproximación sería mejor.

---

## 📌 Conclusión

La separación de variables me dio la solución exacta.

Euler me dio una aproximación numérica.

La diferencia principal es que la solución analítica describe todo el comportamiento, mientras que Euler avanza paso a paso.
