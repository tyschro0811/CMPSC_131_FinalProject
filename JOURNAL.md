Dec 3rd, 2026

Today I was working with the classes, specifically getting their purposes and initial code set up. I set up some of the first class functions, and when I went to run them, it did nothing. I realized that the starter code had no current way of running them (when looking at the main() function). I haven't fully resolved it yet, and will save it for tomorrow because I have some studying to do. 

Dec 6th, 2026

Today I was working with the 2D lists in order to make the transaction matrix. It was very tricky at first figuring out how to have it developed, but eventually I settled on a method that used the categories as indices, with each index corresponding to a specific category, which would ensure the program has a "memory" of which row belongs to which category. This shows there are quite a few ways of having a program know where something needs to go without specifically telling it. Though I wasn't able to run it yet as the code isn't complete, I had a look at it and python isn't throwing any flags. We will see what happens once the code is complete, though I believe it should work. 

Dec 8th, 2026

I finished the rest of the code and it will be debugging from here. I was trying to get my transactions printer to work, and for some reason, it would not recognize the transactions.txt as a file. Eventually, however, I was able to move it to a different portion of the folder and it worked. It would appear the accessed file needs to be within a specific part of the code space.  

Dec 10th, 2026

I was debugging my 2D matrix for the spending tracker, and I ran into quite a few issues, specifically around how to format it nicely and evenly. Eventually, I was able to come up with a convention of using ten spaces for the transaction values and months, and then 15 for the categories. Then, I could simply subtract the length of whatever word I was plugging into that space and add the rest of the space in with space strings using the difference 15 - len(category). There are a lot of cool ways to do this I'm sure, but this shows how we can use the length of our strings as a tool when formatting nicely. 

Dec 12th

I completed more of the project. One of the specific issues I faced was dealing with the monthly budget and how to extract the amount of money spent on each category per month. I settled on a list of dictionaries, with each dictionary corresponding to a specific month and each entry in the dictionary corresponding to a category. It took me some time, but eventually the program was able to go through each transaction, discover its month and category, and place it within the correct dictionary. It looks incredibly messy, but the concept is very satisfying. It was also interesting seeing a list of dictionaries. It was not something I had thought of being a possibility before.

Dec 13th

I finished the coding portion upon completion of the indefinite loop for verifying real numbers are put in. I tried multiple different methods, and even a infinite recursive loop, but I opted for a while loop that goes based off of a system of points. Essentially, as the nested for loop within the while loop tallies points into a string for every number value it finds, the tally will get closer to the length of the actual input. If it is the length of the input, then that means that the whole input was numbers or a negative sign. This would allow the infinite loop to be broken. Some of these problems really require some outside the box thinking, turning it into a puzzle of sorts, which is fun. 
