# ZK Primitives in Python
I am transitioning into Zero Knowledge Engineering. In this repository I build cryptographic and mathematical primitives from scratch using Python to understand the low-level mechanics of ZK circuits.

### Module 1: Galois Field Calculator (`GaloisField.py`)
In standard programming, numbers can grow infinitely. In ZK, everything happens within a Finite Field (modulo a prime `p`). This file contains safe, constrained arithmetic functions (Add, Sub, Mul, Div) using modular arithmetic and Fermat's Little Theorem for modular inverse.
