import numpy as np
import sys

def create_P(h: float, N: int, M: int, C: int):
    # t is P(coin lands on tails), h is P(coin lands on heads)
    t = 1 - h

    P = np.zeros((1+N+M+C, 1+N+M+C))

    # setting up start (S) node in P
    P[0,1] = t
    P[0,1+N] = h

    # adding tail nodes 
    for i in range(1, N):
        P[i, i + 1] = t
        P[i, 1+N] = h
    P[N, N] = 1

    next_start = N + 1

    # adding most heads nodes (MH is a special case)
    for i in range(next_start, next_start+M):
        P[i, i + 1] = h
        P[i, 1] = t

    next_start = next_start + M
    
    # handling MH
    P[N + M, :] = 0
    for j in range(next_start, next_start + C):
        P[N + M, j] = 1 / C

    # adding card nodes
    for i in range(next_start, next_start+C):
        P[i, 0] = 1

    return P, (N, M, C)

def create_A_and_b(P, N, M, C):
    A = P.copy()

    for i in range(P.shape[0]-1):
        A[i, i] = -1

    A[N, :] = 0
    A[N, N] = 1

    A[N+M+C, :] = 0
    A[N+M+C, N+M+C] = 1

    b = np.zeros(P.shape[0])
    b[N+M+C] = 1

    return A, b

# Usage: python markov.py <h> <N> <M> <C>
# h is the probability the coin lands on heads
# N is the number of tails required to lose 
# M is the number of heads required to draw a card
# C is the size of the deck of cards you are trying to draw the Cth card from

# Example Usage: python3 markov.py 0.5 2 3 4

if len(sys.argv) < 4:
    print("Usage: python markov.py <h> <N> <M> <C>")
    sys.exit(1)

h, N, M, C = sys.argv[1:5]
h, N, M, C = float(h), int(N), int(M), int(C)
assert h >= 0 and h <= 1, "h must be between 0 and 1"
assert N >= 1, "N must be >= 1"
assert M >= 1, "M must be >= 1"
assert C >= 1, "C must be >= 1"

P, params = create_P(h, N, M, C )
A, b = create_A_and_b(P, *params)
x, _, _, _ = np.linalg.lstsq(A, b, rcond=None)

# print(f"{P=}")
# print(f"{A=}")
# print(f"{b=}")

print(f"The probability that you reach C before NT from S is {x[0]}")