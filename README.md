# Genetic Kernel Search for QSVMs

This repository is a work in progress.

After working on [Compositional Search for kernels in QSVMs](https://github.com/PauMayench/compositional-qsvm), a project based on the paper *Compositional Optimization of Quantum Circuits for Quantum Kernels of Support Vector Machines*, I started thinking about a different strategy.

Instead of testing all possible gate combinations and building quantum kernels layer by layer, which is computationally expensive and does not scale well with the number of dataset features, this project explores the use of genetic algorithms.

The idea is to start from random existing quantum circuits and evolve them to search for dataset-specific kernels for QSVMs.