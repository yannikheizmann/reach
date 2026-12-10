# FlashAttention

The algorithm's first author presents it at the Stanford MLSys seminar. The argument: approximate attention methods trade quality for lower complexity and often gain no wall-clock speed, because the missing principle is awareness of reads and writes between levels of GPU memory.

FlashAttention computes exact attention and uses tiling to reduce traffic between high-bandwidth memory and on-chip memory.
