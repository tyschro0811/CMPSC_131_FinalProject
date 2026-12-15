# CMPSC_131_FinalProject
Final Project for the course CMPSC_131: Intro to Programming

The program here runs an annual budget tracker. Upon initialization (running the program), you will be presented with a series of options. 
It is important to note that all of these selections are accessed and run through the class BudgetTracker(), and some of them will also rely on a separate class called Transactions(). Responding to the prompt by entering one of the following numbers will result in that specific program being run. Once it has run its course, it will repeat the prompt for the next task. Pressing "12" will end the program and close the loop.

Option "1" allows you to load transactions from a predetermined file, which in this case in the file transactions.txt, also within this repository. The program will go through each of the lines in the file and turn each line into a list of lists, with each secondary list having the components of each transaction (amount, date, category, etc.). 

Option "2" will print each of the transactions in the self.transactions list in a formatted row. 

Option "3" will prompt you for a date, amount, category, and description for a new transaction and add that transaction to your current self.transactions list. In order to complete the addition, you have to submit a valid integer/float with the only exception being a negative sign in front to indicate a purchase. It is possible to bypass this by inserting all hyphens ("---" for example), so try not to do this.  

Option "4" will add up the totals from each of the categories for the year and determine how much has been spent on them. Additionally, any categories that went over budget for any month of the year, according to the self.budget_limits dictionary, will be flagged and the amount over budget will be displayed. 

Option "5" takes each of the transactions in self.transactions and turns each category for each month into a cell in a monthly matrix. It is then formatted and printed to provide information on how much was spent for each category each month. 

Option "6" allows the user to establish a new budget limit for a specific category. 

Option "7" will sort all of the transactions from least to greatest and use a two-pointer search to find values that, when adding their amounts, will sum to 0. This is in order to locate purchase and refund pairs. The drawback of this is that this could also pair two values that are not refunds, just that their values coincidentally sum to zero.

Option "8" will accept a date as an input and search recursively through all of self.transactions in order to find and return transactions that have the same date as what was given. 

Option "9" will export the monthly matrix and the category summary to a file with a specified name by the user as a financial report.

Option "10" will save the current self.transactions list and self.budget_limits list to a file, with the first row of the file being all of the budget limits (in the format category:limit,category:limit, etc.) and every other row after that being a transaction row. 

Option "11" will take a file that has been saved with the format described above and load it, putting all of the transactions into self.transactions and all of the limits into self.budget_limits. 

Option "12" will simply print a message and close the program. 

Known Limitations:

This program is not comprehensive. It is not best suited for tracking spending across multiple years. There are multiple shortcomings such as the two-pointer search for a sum of zero in the refund command and one specific way you can enter a non-number for a purchase amount (----)(everything else will be rejected). These should be avoided. Additionally, the formatting of the matrix will be destroyed should a number that is too large be entered, so try and take that into account. 

Save File Format:

As previously stated, once a current state is saved, a new file of the users choice of name will be created and its first row will be an ordered list of the budget limit (category:limit,category:limit,). All the rest of the rows will be lines containing transactions, with one transaction per line in the format "date,description,category,amount" (all as one string).
