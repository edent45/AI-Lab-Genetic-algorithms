# Genetic Algorithms Lab – AI Labs 1, University of Haifa

**Author:** [Eden]  
**Course:** Artificial Intelligence Lab 1 
**Instructor:** Shay Boshinsky  

## Project Overview
This repository contains the implementation and analysis of **Genetic Algorithms (GA)** applied to several problem domains as part of the AI Lab 1 course. The primary goal was to extend a simple GA example introduced in lectures to include advanced metrics, operators, heuristics, and additional problem instances.

The project focuses on:  
- Evolutionary search for a target string using letter-distance heuristics  
- Measuring population fitness, genetic diversity, and selection pressure  
- Supporting multiple crossover operators and mutation strategies  
- Introducing additional heuristics (Longest Common Subsequence)  
- Solving combinatorial problems such as **Bin Packing**  
- Experimenting with problem-solving in **Kaggle ARC puzzles**  

## Features
- **Genetic Algorithm Core**
  - Configurable crossover: Single, Two-Point, Uniform  
  - Mutation strategies and probabilities  
  - Fitness calculation with mean, standard deviation, best/worst individuals  
  - Clock ticks and elapsed time measurement per generation  
- **Analysis & Visualization**
  - Generation-by-generation fitness plots (line and boxplot)  
  - Selection pressure metrics: Fitness variance, Top-Average ratio  
  - Genetic diversity metrics: allele count, population entropy, pairwise distances  
- **Advanced Heuristics**
  - Longest Common Subsequence (LCS) bonus  
  - Exploitation vs. Exploration analysis  
- **Problem Instances**
  - String-matching benchmark  
  - Bin Packing optimization  
  - Kaggle ARC puzzle solver (JSON input)  
