# Bayes Theorem - Manual Implementation

## Project Overview

This project demonstrates Bayes' Theorem using simple Weather and Play datasets.

The objective is to calculate:

P(Play = Yes | Weather)

using prior probabilities, likelihoods, evidence, and posterior probabilities.

---

## Dataset

Weather:

* Sunny
* Rainy
* Cloudy

Play:

* Yes
* No

---

## Prior Probabilities

P(Play = Yes) = 0.7

P(Play = No) = 0.3

---

## Likelihood

For Sunny weather:

P(Sunny | Play = Yes) = 0.285714

---

## Evidence

P(Sunny) = 0.4

---

## Bayes Theorem

P(Play = Yes | Sunny)

= P(Sunny | Play = Yes) × P(Play = Yes) / P(Sunny)

= 0.285714 × 0.7 / 0.4

= 0.5

---

## Conclusion

The probability of playing when the weather is Sunny is:

P(Play = Yes | Sunny) = 0.5

This project successfully demonstrates the application of Bayes' Theorem using manually computed prior, likelihood, evidence, and posterior probabilities.
