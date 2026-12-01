# FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness

An IO-aware algorithm computes exact dense softmax attention while reducing slow-memory traffic and avoiding materialization of the full attention matrix.

## Mechanism

Tiling and online softmax let partial results be combined with the correct normalization. The backward pass recomputes intermediates rather than storing the entire score and probability matrices. The paper analyzes memory transfers and reports runtime and memory measurements on specified GPUs and tasks.

## What does not change

Exactness is up to ordinary floating-point differences. Dense attention still requires quadratically many query-key interactions; the improvement is not a linear-time replacement of the attention function. A speedup number must be read with its sequence length, baseline implementation, precision, and hardware.

*Reader's note, not the publisher abstract.*
