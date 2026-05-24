import sys
from utils import init_file, add_expense, get_expenses, get_total, get_summary, get_month_expenses, delete_expense, edit_expense

def main():
	init_file()
	
	if len(sys.argv) < 2:
		print("使い方: add / list / total")

	command = sys.argv[1]
	
	if command == "add":
		try:
			amount = int(sys.argv[2])
			category = sys.argv[3]
			memo = sys.argv[4]
			add_expense(amount, category, memo)
			print("追加しました!")
		except Exception as e:
			print(e)

	elif command == "list":
		expenses = get_expenses()
		for i, e in enumerate(expenses):
			print(f"{i + 1} | {e['date']} | {e['amount']}円 | {e['category']} | {e['memo']}")
	elif command == "total":
		total = get_total()
		print(f"合計: {total}円")
	elif command == "summary":
		summary = get_summary()
		
		for category, total in summary.items():
			print(f"{category}: {total}円")		
	elif command == "month":
		try:
			month = sys.argv[2]
			expenses = get_month_expenses(month)

			for e in expenses:
				print(f"{e['date']} | {e['amount']}円 | {e['category']} | {e['memo']}")
		except IndexError:
			print("使い方: month 2026-05")
	elif command == "delete":
		try:
			index = int(sys.argv[2]) - 1
			delete_expense(index)
			print("削除しました")
		except Exception as e:
			print(e)
	elif command == "edit":
		try:
			index = int(sys.argv[2]) - 1
			new_amount = int(sys.argv[3])
			
			edit_expense(index, new_amount)
			print("更新しました")
		except Exception as e:
			print(e)
	else:
		print("不明なコマンド")

if __name__ == "__main__":
	main() 
