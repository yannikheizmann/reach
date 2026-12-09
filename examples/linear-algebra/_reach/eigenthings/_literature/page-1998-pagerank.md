# The Anatomy of a Large-Scale Hypertextual Web Search Engine

The paper that launched Google describes PageRank, and PageRank is an eigenvalue problem: the web as a giant matrix of links, and a page's importance as the principal eigenvector of that matrix, computed by power iteration.

## What to read

Section 2.1 defines PageRank through the random surfer; Section 4.5 shows the ranking computation at web scale. The engineering around it, crawling, indexing, storage, is as much the paper's point as the ranking itself.

## Why it lives here

The eigenvector you meet in a textbook as $\lambda$ of a 2 by 2 matrix is the same object that ordered the early web. Scale did not change the mathematics; it only made the power method the only game in town.
