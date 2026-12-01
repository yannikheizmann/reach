# Improving Language Understanding by Generative Pre-Training

Generative pretraining of a Transformer language model followed by supervised task adaptation improves a range of language-understanding evaluations.

## Contribution

The report combines next-token pretraining on unlabeled text with task-specific fine-tuning. It adapts input formatting for tasks such as entailment and question answering, allowing much of the same pretrained architecture to be reused.

## Read carefully

This is the first GPT report, not the later GPT-2 zero-shot or GPT-3 few-shot study. The central pipeline includes parameter updates for downstream tasks. In-context examples without weight updates are a different adaptation mechanism.

*Reader's note, not the publisher abstract.*
