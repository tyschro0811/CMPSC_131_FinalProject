Dec 3rd, 2026
Today I was working with the classes, specifically getting their purposes and initial code set up. I set up some of the first class functions, and when I went to run them, it did nothing. I realized that the starter code had no current way of running them (when looking at the main() function). I haven't fully resolved it yet, and will save it for tomorrow because I have some studying to do. 

Dec 6th, 2026
Today I was working with the 2D lists in order to make the transaction matrix. It was very tricky at first figuring out how to have it be developed, but eventually I settled on a method that used the categories as indices so I could ensure the program has a "memory" of which row belongs to each category. Though I wasn't able to run it yet as the code isn't complete, I had a look at it and python isn't throwing any flags. We will see what happens once the code is complete, though I believe it should work. 

Dec 8th, 2026
I finished the rest of the code and it will be debugging from here. I was trying to get my transactions printer to work, and for some reason, it would not recognize the transactions.txt as a file. Eventually, however, I was able to move it to a different portion of the folder and it worked. 

Dec 10th, 2026
I was debugging my 2D matrix for the spending tracker, and I ran into quite a few issues, specifically around how to format it nicely and evenly. Eventually, I was able to come up with a convention of using ten spaces for the transaction values and months, and then 15 for the categories. Then, I could simply subtract the length of whatever word I was plugging into that space and add the rest of the space in with space strings using the difference 15 - len(category).

