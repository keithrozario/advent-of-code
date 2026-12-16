oh my goodness.

Look at `02.py` and then `03.py`, I went down a rabbit hole with 02, not only is **way** more complex, it's also **way** slower. Sometimes you write simpler programs that are easier to read, at the expense of performance -- but this was a less performant version at a much more difficult to read/understand program.

I thought it was good to perform this braindump after completing 03.py in under 30 minutes, just to ensure I capture where I went wrong and hopefully don't repeat this mistake.

I tried doing all of these exercises without any coding assistant -- I could prompt gemini for some guidance and help, but not to write the actual code.

I actually had a nice elegant solution to part 2, but the scale of the problem meant it couldn't work for so many points. Instead of re-evaluating, I tried to force-fit my solution which resulted in the 'monstrosity' that is `02.py`

It does some "smart" things, like evaluate all pairs of points of edges, and group those edges by length. Since squares are equal length, we then compare each "vector" of similar edge lengths, and then determine if they're 90 degrees intersect. And finally find the last point. 

It sounds terrible. But I was convinced this was the way. 

The simpler solution in `03.py` notes if we loop through each point, and assume that point is the top-left, we can then reduce the space for comparisons to just points that are to the right and above (or same row) as it. We just those points, we can determine the bottom-right and bottom-left points, and check if those points exists.

I did stutter for a bit, because you can a top-left-point (A) with a negative slop (a row below) to some point below it, but if there was such a point, there must be a point (B) to the left of that point that has a positive slop to it -- which actually would make B the top-left and not A.

In the monstrosity, we performed too many steps with too many permutations.

In the elegant solution, we reduced the number of permutations by assuming each point is already the top-left. Then we reduced the steps for each permutation by simple arithmetic calculation and checking if those points exists as "#".

The one commmonality was "get_points", we got all points on the board and saved them as a list of tuples. This was a very good helper function and exists across both answers (aside from the read-file function).

I'm just so happy that my thinking on the problem cleared up -- somewhere while showering actually :) ... and that clarity translated to a much cleaner and simpler solution.



