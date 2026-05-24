import csv
from datetime import datetime

FILE_NAME = "data.csv"

def init_file():
	try:
		with open(FILE_NAME, "x", newline="",encoding="utf-8") as f:
			writer = csv.writer(f)
			writer.writerow(["date", "amount", "category", "memo"])
	except FileExistsError:
		pass

def add_expense(amount, category, memo):
	date = datetime.now().strftime("%Y-%m-%d")
	
	with open(FILE_NAME, "a", newline="", encoding="utf-8") as f:
		writer = csv.writer(f)
		writer.writerow([date,amount,category,memo])


def get_expenses():
	with open(FILE_NAME, "r", encoding="utf-8") as f:
		reader = csv.DictReader(f)
		return list(reader)

def get_total():
	expenses = get_expenses()
	return sum(int(e["amount"]) for e in expenses)

def get_summary():
	expenses = get_expenses()

	summary = {}

	for e in expenses:
		category = e["category"]
		amount = int(e["amount"])

		if category not in summary:
			summary[category] = 0
		
		summary[category] += amount
	return summary

def get_month_expenses(month):
	expenses = get_expenses()
	result = []
	
	for e in expenses:
		if e["date"].startswith(month):
			result.append(e)
	return result

def delete_expense(index):
	expenses = get_expenses()
	new_expenses = []
	
	for i, e in enumerate(expenses):
		if i != index:
			new_expenses.append(e)
	
	with open(FILE_NAME, "w", newline="", encoding="utf-8") as f:
		writer = csv.writer(f)
		writer.writerow(["date", "amount", "category", "memo"])

		for e in new_expenses:
			writer.writerow([
				e["date"],
				e["amount"],
				e["category"],
				e["memo"]
			])


def edit_expense(index, new_amount):
	expenses = get_expenses()
	
	for i, e in enumerate(expenses):
		if i == index:
			e["amount"] = str(new_amount)
		with open(FILE_NAME,"w", newline="", encoding="utf-8") as f:
			writer = csv.writer(f)

			writer.writerow(["date", "amount", "category", "memo"])
			
			for e in expenses:
				writer.writerow([
					e["date"],
					e["amount"],
					e["category"],
					e["memo"]
				])
