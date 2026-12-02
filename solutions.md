# Solutions

## Day 1

I used a dictionary to accumulate counts of ids. 

Then take a sorted list of the values in the dictionary, ordering ids by frequency. 

For **Part 1**, take a slice from the *front* of the list to find the counts, for **Part 2**, the *end*. Assume that those counts are unique (otherwise the problem won't have a unique solution). This required a bit of refactoring to get a neat solution to both parts. 

Then reverse lookup to find the ids corresponding to the counts. That's done in an inefficient way by iterating through the dictionary -- a better solution would be to keep an inverted dictionary of counts to ids, but I'm coding this for speed of coding rather than speed of execution!

## Day 2

For **Part 1**, I used a dictionary to map colours to their relative "positions". Can then use modular arithmetic (with a test for the edge case) to calculate distances between successive lights. 

For **Part 2**, the maximal distance will be obtained by considering the lights in "reverse" order, e.g. ```rybgyo```.  So I first calculate counts of each light, then use those counts to construct a string with appropriate duplications and then pass that to the solution for **Part 1**. Again, there was a bit of refactoring to expose the Part 1 solution nicely -- will need to consider this for later days. 






