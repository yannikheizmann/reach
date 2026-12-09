# An Iteration Method for the Solution of the Eigenvalue Problem of Linear Differential and Integral Operators

Lanczos' method finds a few eigenvalues of a matrix too large to think about directly, by iteratively building a small tridiagonal matrix whose eigenvalues approximate the extremes of the original.

## What to read

The paper works from operators, not matrices, and arrives at the three-term recurrence that bears the author's name. The recurrence is the whole engine: each new direction is orthogonalized against only the previous two, which is both the method's efficiency and its numerical Achilles heel.

## Why it lives here

Everything in the eigenthings watchlist asks what eigenvalues are; this paper asks how to actually get them when the matrix has billions of rows. Every large-scale computation of spectra today, search engines included, walks in this paper's footsteps.
