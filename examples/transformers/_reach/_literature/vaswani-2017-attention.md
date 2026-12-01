# Attention Is All You Need

The original Transformer replaces recurrence and convolution in a translation encoder-decoder with attention and position-wise feed-forward computation.

## What to read

Section 3 specifies scaled dot-product attention, multiple heads, masking, positional encodings, residual additions, and normalization. Section 5 gives the training recipe. Section 6 reports translation and parsing evaluations.

## Keep the versions distinct

The original blocks use post-normalization, ReLU feed-forward layers, and sinusoidal or learned absolute positions. A modern pre-norm, rotary-position, gated decoder is a descendant, not a literal implementation of every original choice. Reported translation gains support the tested architecture and training setup, not a claim that attention universally dominates recurrence.

*Reader's note, not the publisher abstract.*
