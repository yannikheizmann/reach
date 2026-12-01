# Long Short-Term Memory

Long short-term memory introduces gated recurrent memory designed to preserve error signals over long time intervals.

## Contribution

An additive memory path, controlled by multiplicative gates, reduces the repeated uncontrolled transformations that make ordinary recurrent training difficult. The work established a practical route to learning longer temporal dependencies.

## Historical distinction

The 1997 architecture should not be silently equated with every modern LSTM cell. In particular, the familiar forget gate was introduced in later work. LSTM also remains recurrent: preserving memory and parallelizing all sequence positions are different problems.

*Reader's note, not the publisher abstract.*
