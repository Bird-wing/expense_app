import sys, psycopg2
from db_utils import connect_db, add_expense, get_expenses, get_total, get_summary, get_month_expenses, delete_expense, edit_expense

def main():

	if len(sys.argv) < 2:
		print("使い方: add / list / total")
	
	command = sys.argv[1]

	conn = connect_db( "appuser", "bard1220wing")
	cur = conn.cursor()
	
	if command == "add":
		try:
			amount = int(sys.argv[2])
			category = sys.argv[3]
			memo = sys.argv[4]
			add_expense(cur, amount, category, memo)
			print("追加しました!")
			conn.commit() 
		except Exception as e:
			print(e)

	elif command == "list":
		
		expenses = get_expenses(cur)
		for expense in expenses:
			print(expense)
		#for i, e in enumerate(expenses):
		#	print(f"{i + 1} | {e['date']} | {e['amount']}円 | {e['category']} | {e['memo']}")
	
	elif command == "total":
		total = get_total(cur)
		print(total)

	elif command == "summary":
		summary = get_summary(cur)
		
		for row in summary:
			print(row)

	elif command == "month":
		try:
			month = sys.argv[2]
			expenses = get_month_expenses(cur, month)

			for e in expenses:
				print(e)
		except IndexError:
			print("使い方: month 2026-05")

	elif command == "delete":
		try:
			index = int(sys.argv[2])
			delete_expense(cur, index)
			print("削除しました")
			conn.commit()
		except Exception as e:
			print(e)
	elif command == "edit":
		try:
			index = int(sys.argv[2])
			new_amount = int(sys.argv[3])
			
			edit_expense(cur, index, new_amount)
			print("更新しました")
			conn.commit()
		except Exception as e:
			print(e)
	else:
		print("不明なコマンド")

if __name__ == "__main__":
	main() 
