# A Mathematical Framework for Transformer Circuits

A framework for decomposing attention-only Transformers into residual-stream paths and query-key and output-value computations.

## Contribution

The analysis starts with zero-, one-, and two-layer toy models. It treats heads as additive contributions to a shared residual stream, separates attention routing from the transformation of retrieved information, and studies how heads compose. Two-layer examples motivate the induction-head circuit.

## Evidence boundary

The tractable models omit feed-forward layers and simplify other details. Their mathematical decomposition is useful, but the paper does not claim a full reverse engineering of large language models. Its explicit simplifications matter when transferring the intuition to normalized, nonlinear, deep networks.

*Reader's note, not the publisher abstract.*
