# Training Compute-Optimal Large Language Models

An empirical study of how to allocate a fixed language-model training budget between parameter count and training tokens.

## Evidence

The study trained over 400 models and used multiple fitting approaches to estimate compute-optimal allocations. Chinchilla tested the recommendation at 70 billion parameters and 1.4 trillion tokens using a budget comparable to Gopher's.

## Interpreting the figure

The scaling illustration uses the paper's parametric loss decomposition, with coefficients from Appendix D, rather than digitized experimental curves. Its exponents imply a slightly different allocation from an exactly constant tokens-per-parameter rule. The approximate 20-to-one ratio describes the flagship run, not a theorem valid for all budgets, data distributions, or deployment objectives.

*Reader's note, not the publisher abstract.*
