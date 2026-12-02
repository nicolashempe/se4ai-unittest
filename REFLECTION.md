# Reflection

Name: Nicolas Ernesto Hempe Ardila

Answer each question in 1–2 sentences.

**1. How many bugs did your tests catch in your first bug hunt, and how many at the end?**

> My tests caught 10 out of 11 bugs in the first bug hunt. After adding a test for the missed equality bug, they caught all 11 bugs, achieving a mutation score of 100%.

**2. Pick one bug your first tests missed. What kind of input did you not think of, and which test did you add to catch it?**

> My initial tests missed bug09 because I did not consider fractions with the same numerator but different denominators. I added a test comparing Rational(1, 2) and Rational(1, 3) to verify that they are not equal.
