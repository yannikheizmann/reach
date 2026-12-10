# Understanding Transformers

A bounded, source-backed explanation of the Transformer architecture and
its major extensions through representative work published by 2023.

## Questions

- Why did attention replace recurrence in the original translation model?
- What does each architectural component compute?
- How do objectives and visibility distinguish encoder, decoder, and
  encoder-decoder models?
- Which costs do sparse attention, linear attention, FlashAttention,
  and decoding optimizations actually reduce?
- What evidence supports an explanation of model behavior?

## Editorial rules

Explain assumptions and matrix shapes. Separate measured results from
analytic illustrations. Keep claims tied to the cited setup. Do not
present a bibliography as exhaustive or extrapolation as a guarantee.

The figures are original vector illustrations computed from the stated
formulas, except the explicitly labeled block schematic. They use the
webapp's typography and palette. Figure captions state assumptions and
distinguish synthetic examples from trained-model measurements.

Bibliographic titles and authors for arXiv works are retrieved from the
official API. Publication venues and years refer to the identified
versions; preprints are labeled as such. Citation edges are included only
when the referenced title is verified in the citing work's source text.

Videos are a watchlist, not sources: no claim on a topic's page rests on
one. Each title, channel and year is read from the video's own public
page. A note states only what the video's title, chapter list or
description supports, in original wording. Some recordings are newer than
the 2023 bound on the literature, because they explain earlier work.

## Boundaries

This is an educational account, not a current model leaderboard. It omits
an exhaustive treatment of multimodal systems, quantization, distributed
training, retrieval augmentation, modern context-extension methods,
and later alignment methods. No claim of complete mechanistic
understanding or universally optimal training practice is made.
