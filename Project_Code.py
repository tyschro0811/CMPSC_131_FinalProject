import math
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
class Transaction:
    def __init__(self, date: str, description: str, category: str, amount: float):
        self.date = date # "MM/DD/YYYY"
        self.description = description
        self.category = category
        self.amount = amount

    def to_line(self) -> str:
        return self.date + "," + self.description + "," + self.category + "," + self.amount

        
    def __str__(self) -> str:
    # TODO: return a nicely formatted, human-readable one-line summary
        return "The entered transaction has been recorded and saved."

class BudgetTracker:

    def __init__(self):
        self.transactions = [] # list of Transaction objects
        self.budget_limits = {} # category (str) -> monthly limit (float)

    # ---------- Loading data ----------

    def load_from_file(self, filename: str) -> None:

        with open(filename, "r") as file:
            everything = file.readlines()

        for line in everything:
            line = line.strip()
            line = line.strip("\n")
            line = line.split(",")
            self.transactions.append(line)
        pass
            
    def add_transaction(self, date: str, description: str, category: str, amount: float) -> None:

        transac = Transaction(date, description, category, amount)
        new_list = []
        new_list.append(date)
        new_list.append(description)
        new_list.append(category)
        new_list.append(amount)
        self.transactions.append(new_list)
        print(transac.__str__())


    # ---------- Category summary (dictionaries) ----------
    def category_totals(self) -> dict:

    # TODO: iterate self.transactions, accumulate into a dict
        transac_dict = {}
        for line in self.transactions:
            if line[2] in transac_dict:
                transac_dict[line[2]] += float(line[3])
            else:
                transac_dict[line[2]] = float(line[3])
        return transac_dict

    def set_budget_limit(self, category: str, limit: float) -> None:

        self.budget_limits[category] = limit
        print(f"The monthly budget limit for {category} was set to {limit}$.")

        pass

    def print_category_summary(self) -> None:

        monthly_expenses = []
        transac_dict = self.category_totals()
        for category in transac_dict:
            print(f"The {category} category has {transac_dict[category]}$ for its total expenses.")
        for line in self.transactions:
            if len(monthly_expenses) == int(line[0][0:2]):
                if line[2] in monthly_expenses[int(line[0][0:2]) - 1]:
                    monthly_expenses[int(line[0][0:2]) - 1][line[2]] += round(float(line[3]), 2)
                else:
                    monthly_expenses[int(line[0][0:2]) - 1][line[2]] = round(float(line[3]), 2)
            else:
                while len(monthly_expenses) != int(line[0][0:2]):
                    monthly_expenses.append({})
                monthly_expenses[int(line[0][0:2]) - 1][line[2]] = round(float(line[3]), 2)

        for i in range(len(monthly_expenses)):
            for category in transac_dict:
                if category in self.budget_limits:
                    if category in monthly_expenses[i]:
                        if abs(monthly_expenses[i][category]) > abs(float(self.budget_limits[category])):
                            print(f"The category {category} was over budget for the month of {MONTHS[i]} by {round(abs(monthly_expenses[i][category]) - abs(float(self.budget_limits[category])), 2)}$.")
        pass

# ---------- Monthly matrix (2D lists) ----------
    def build_monthly_matrix(self) -> tuple:


        
        return_matrix = []
        transactions = self.transactions
        categories_list = []
        for line in transactions:
            append_list = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
            if line[2] in categories_list:
                idx = 0
                for i in range(len(categories_list)):
                    if categories_list[i] == line[2]:
                        idx = i
                return_matrix[idx][int(line[0][0:2]) - 1] += round(float(line[3]), 2)
            else: 
                append_list[int(line[0][0:2]) - 1] += round(float(line[3]), 2)
                categories_list.append(line[2])
                return_matrix.append(append_list)
        return (return_matrix, categories_list)

    def print_monthly_matrix(self) -> None:
        matrix = self.build_monthly_matrix()
        monthly_matrix = matrix[0]
        categories_list = matrix[1]

        print("                      Jan       Feb       Mar       Apr       May       Jun       Jul       Aug       Sep       Oct       Nov       Dec")
        print("-"*135)
        for i in range(len(monthly_matrix)):
            print(f"{categories_list[i] + " "*(15-len(categories_list[i]))}" + self.recursive_printer(monthly_matrix[i]))
        # TODO
        pass

    def recursive_printer(self, lst: list) -> str:
        if len(lst) == 1:
            return " "*(10 - len(str(lst[0]))) + str(lst[0])
        else: 
            return  " "*(10 - len(str(lst[0]))) + str(lst[0]) + str(self.recursive_printer(lst[1:len(lst)]))
        
    # ---------- Two-pointer refund matching ----------
    def find_refund_matches(self) -> list:

        transactions = self.transactions
        sorted_transactions = []
        while transactions != []:
            new_min = -math.inf
            for i in range(len(transactions)):
                if float(transactions[i][3]) > new_min:
                    new_min_transaction = transactions[i]
                    new_min = float(transactions[i][3])
                    temp = transactions[i]
                    transactions[i] = transactions[0]
                    transactions[0] = temp
            sorted_transactions.append(new_min_transaction)
            transactions = transactions[1: len(transactions)]
        i = 0
        j = len(sorted_transactions) - 1
        refund_list = []
        while i < j:
            if float(sorted_transactions[i][3]) + float(sorted_transactions[j][3]) == 0:
                new_tuple = (sorted_transactions[j], sorted_transactions[i])
                refund_list.append(new_tuple)
                i += 1
                j -= 1
            elif abs(float(sorted_transactions[i][3])) > abs(float(sorted_transactions[j][3])):
                i += 1
            else:
                j -= 1
        for j in range(len(refund_list)):
            for i in range(len(refund_list[j])):
                print(f"Date: {refund_list[j][i][0]}" + " "*(10 - len(refund_list[j][i][0])) + f"    Category: {refund_list[j][i][2]}" + " "*(15 - len(refund_list[j][i][2])) + f"Description: {refund_list[j][i][1]}" + " "*(20 - len(refund_list[j][i][1])) + f"Amount: {refund_list[j][i][3]}")
        return refund_list

    # ---------- Recursive binary search by date ----------
    def find_transactions_by_date(self, target_date: str) -> list:

        transactions = self.transactions
        lst = []

        return_list = self.recursive_search(transactions, target_date, lst)
        for i in range(len(return_list)):
            print(f"Date: {return_list[i][0]}" + " "*(10 - len(return_list[i][0])) + f"    Category: {return_list[i][2]}" + " "*(15 - len(return_list[i][2])) + f"Description: {return_list[i][1]}" + " "*(20 - len(return_list[i][1])) + f"Amount: {return_list[i][3]}")
        return return_list


    def recursive_search(self, file: list, date: str, lst: list):
        if file == []:
            return lst
        if file[0][0] == date:
            lst.append(file[0])
        if file[len(file) - 1][0] == date:
            lst.append(file[len(file) - 1])
        return self.recursive_search(file[1:len(file) - 1], date, lst)



                                        
    # ---------- Export / save / load ----------
    def export_report(self, filename: str) -> None:

        filename = filename + ".txt"
        with open(filename, "w") as file:
            matrix = self.build_monthly_matrix()
            categories_list = matrix[1]
            monthly_matrix = matrix[0]

            transac_dict = self.category_totals()
            file.write("MONTHLY FINANCE MATRIX\n \n")
            file.write(" "* 5 + " "*5 + " "*5 + "       Jan       Feb       Mar       Apr       May       Jun       Jul       Aug       Sep       Oct       Nov       Dec\n")
            file.write("-"*135 + "\n")
            for i in range(len(monthly_matrix)):
                file.write(f"{categories_list[i] + " "*(15-len(categories_list[i]))}" + self.recursive_printer(monthly_matrix[i]) + "\n")
            file.write("\n \n \n")


            file.write("ANNUAL CATEGORY SUMMARY\n \n")
            monthly_expenses = []
            transac_dict = self.category_totals()
            for category in transac_dict:
                file.write(f"The {category} category has {transac_dict[category]}$ for its total expenses.\n")


            for line in self.transactions:
                if len(monthly_expenses) == int(line[0][0:2]):
                    if line[2] in monthly_expenses[int(line[0][0:2]) - 1]:
                        monthly_expenses[int(line[0][0:2]) - 1][line[2]] += round(float(line[3]), 2)
                    else:
                        monthly_expenses[int(line[0][0:2]) - 1][line[2]] = round(float(line[3]), 2)
                else:
                    while len(monthly_expenses) != int(line[0][0:2]):
                        monthly_expenses.append({})
                    monthly_expenses[int(line[0][0:2]) - 1][line[2]] = round(float(line[3]), 2)
            file.write("\n \n \n")
            file.write("BUDGET EXCESSES (IF APPLICABLE)\n \n")
            for i in range(len(monthly_expenses)):
                for category in transac_dict:
                    if category in self.budget_limits:
                        if category in monthly_expenses[i]:
                            if abs(monthly_expenses[i][category]) > abs(float(self.budget_limits[category])):
                                file.write(f"The category {category} was over budget for the month of {MONTHS[i]} by {round(abs(monthly_expenses[i][category]) - abs(float(self.budget_limits[category])), 2)}$.\n")



    def save_session(self, filename: str) -> None:

        # TODO: pick a simple line-based format; document it in your READM
        filename = filename + ".txt"
        with open(filename, "w") as file:
            for category in self.budget_limits:
                file.write(str(category) + ":" + str(self.budget_limits[category]) + ",")
            file.write("\n")
            for i in range(len(self.transactions) - 1):
                transac = Transaction(self.transactions[i][0], self.transactions[i][1], self.transactions[i][2], self.transactions[i][3])
                file.write(transac.to_line() + "\n")
            transac = Transaction(self.transactions[len(self.transactions) - 1][0], self.transactions[len(self.transactions)- 1][1], self.transactions[len(self.transactions) - 1][2], self.transactions[len(self.transactions) - 1][3])
            file.write(transac.to_line())

    
    def load_session(self, filename: str) -> None:

        filename = filename + ".txt"
        with open(filename) as file:
            everything = file.readlines()

        budget_list = everything[0].strip().split(",")

        for i in range(len(budget_list) - 1):
            set = budget_list[i].split(":")
            self.budget_limits[set[0]] = set[1]

        for i in range(1, len(everything)):
            append_list = everything[i].strip().strip("\n").split(",")
            self.transactions.append(append_list)


def get_valid_amount(prompt: str) -> float:

    
    choice = input(prompt) 
    key = ""
    while len(key) < len(choice):
         choice = input(prompt)
         for i in choice:
            if ord(i) <= 57 and ord(i) >= 48:
                key += "0"
            elif ord(i) == 45:
                key += "0"
            else:
                pass
    return choice



def main() -> None:
    tracker = BudgetTracker()
    while True:
        print("\n===== FinTrack Menu =====")
        print("1. Load transactions from file")
        print("2. View all transactions")
        print("3. Add a new transaction")
        print("4. Category summary")
        print("5. Monthly spending matrix")
        print("6. Set a budget limit")
        print("7. Find refund/purchase matches")
        print("8. Search for a transaction by date")
        print("9. Export report to file")
        print("10. Save session")
        print("11. Load session")
        print("12. Quit")
        choice = input("Choose an option: ").strip()
        if choice == "1":
            tracker.load_from_file("transactions.txt")
        if choice == "2":
            for line in tracker.transactions:
                print(line)
        if choice == "3":
            date = input("Please enter the date of the transaction:")
            amount = get_valid_amount("Please enter the amount of the transaction:")
            category = input("Please enter the category you would like to put the transaction under:")
            description = input("Please add a description for this transaction:")
            tracker.add_transaction(date, description, category, amount)
        if choice == "4":
            tracker.print_category_summary()
        if choice == "5":
            tracker.print_monthly_matrix()
        if choice == "6":
            category = input("What is the category of whose budget you would like to limit?:")
            limit = input("What is the amount you would like to limit it to?:")
            tracker.set_budget_limit(category, limit)
        if choice == "7":
            tracker.find_refund_matches()
        if choice == "8":
            date = input("What is the date you would like to search for? (Please insert in the format 08/24/1294):")
            tracker.find_transactions_by_date(date)
        if choice == "9":
            filename = input("What is the name of the file you would like to save this to? (do not include the .txt):")
            tracker.export_report(filename)
        if choice == "10":
            filename = input("What is the name of the file you would like to save this session to? (do not include the .txt):")
            tracker.save_session(filename)
        if choice == "11":
            filename = input("What is the name of the file that you would like to load? (do not include the .txt):")
            tracker.load_session(filename)
        if choice == "12":
            print("Goodbye!")
            break

if __name__ == "__main__":
    main()
