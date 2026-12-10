# Let's build the GPT Tokenizer

The tokenizer of the GPT series, built from scratch in code. The lecture treats tokenization as its own stage of the pipeline, with its own training set and its own algorithm, byte-pair encoding, and with two functions at the end: encode from strings to tokens, and decode back.

It starts from Unicode code points and UTF-8 bytes, and it argues that many odd behaviors of language models trace back to this stage.
