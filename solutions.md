# Solutions

## Day 1

I used a dictionary to accumulate counts of ids. 

Then take a sorted list of the values in the dictionary, ordering ids by frequency. 

For **Part 1**, take a slice from the *front* of the list to find the counts, for **Part 2**, the *end*. Assume that those counts are unique (otherwise the problem won't have a unique solution). This required a bit of refactoring to get a neat solution to both parts. 

Then reverse lookup to find the ids corresponding to the counts. That's done in an inefficient way by iterating through the dictionary -- a better solution would be to keep an inverted dictionary of counts to ids, but I'm coding this for speed of coding rather than speed of execution!

## Day 2

For **Part 1**, I used a dictionary to map colours to their relative "positions". Can then use modular arithmetic (with a test for the edge case) to calculate distances between successive lights. 

For **Part 2**, the maximal distance will be obtained by considering the lights in "reverse" order, e.g. ```rybgyo```.  So I first calculate counts of each light, then use those counts to construct a string with appropriate duplications and then pass that to the solution for **Part 1**. Again, there was a bit of refactoring to expose the Part 1 solution nicely -- will need to consider this for later days. 

## Day 3

Parse the input into an array of 1s and 0s. 

For **Part 1** find the width of the forest. For each cell in the forest, check all possible squares with that cell as origin -- width of the forest gives us a max size. Check involves summing all corners, e.g.

* (x,y)
* (x+w,y)
* (x,y+w)
* (x+w,y+w)

For **Part 2**, the square check is more complex.  For each width, we iterate over potential rotations and check whether a rotation yields a square. The coordinates here are:

* (x,y)
* (x+w-r,y+r)
* (x+w-2r,y+w)
* (x-r,y+w-r)

A gotcha here was that I was using a list of lists to represent the forest and relied on ```IndexError``` to catch out of bounds. But of course Python allows negative indexing, so we needed an extra check. I caught this with the given test data. This is not a particularly  efficient solution! 

## Day 4

For **Part 1**, a minimal pattern will only contain the characters required. Generate possible patterns and brute force it. This works for Part 1. 

For **Part 2** I tried (breadth first) search, but realised pretty soon that the search space is just too big, even allowing for pruning the tree where we know what the character is. Spent a while banging my head against it, then realised (next morning), that we don't need to *find* the solution, just know that the solution exists. So for successive lengths i, we chunk the string into i-length parts and check whether all the characters at the same offset in those chunks are either the same or question marks. If they're not, then there isn't a solution with that length and we increment.

## Day 5

**Part 1** is straightforward, but I perhaps over-engineered this one, implementing a bunch of classes representing operations. We then produce all possible combinations of up to three button presses, evaluate the result and add to a set, returning the sum.

For **Part 2**, we keep a set of all numbers that can be produced. Loop round, applying each operation to all numbers produced do far and adding to the collection if if the result is not there. Stop when you've been through a cycle without adding a number, and then return the sum

This was the first incorrect submission of the year -- I messed up the edge case, checking for ```< 9999```` rather than ```<=9999``` to ensure all results are four digits or less. Doh!

## Day 6

For **Part 1**, build a dictionary of all connections. Need to add them both ways. Then find the edges and remove them --  they will be all the lights with less than 4 connections. 
Repeat until there is only one left. 

**Part 2**

First get the lights into a grid. 

Part 1 gives you a way of finding concentric circles. If we can align these, we get the grid. 

## Day 7

**Part 1**. Build a dependency graph, then use depth-first traversal to construct a list and use that to calculate the location. Again, perhaps a bit of over-engineering in building classes to support the task. 

For **Part 2**, the instructions are a bit cryptic, but my assumption is that we use the locations of things to draw a map that will have a big X on it. 

## Day 8

**Part 1** Easily done with a while loop and some string slicing. 

## Day 9

**Part 1**. Every trace is in two directions. Obstructions are fixed -- a damaged trace was a trace not an obstruction. 

Check neighbours, fill in as necessary and iterate until no change. 

## Day 10


## Day 11 

**Part 1** Build a little machine
