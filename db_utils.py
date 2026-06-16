import psycopg2
#postgresqlライブラリ
from datetime import datetime

def connect_db( user, password):
	conn = psycopg2.connect(
		dbname = "expense_app",
		user = user,
		password = password,
		host = "127.0.0.1"
	)
	return conn

def add_expense( cur, amount, category, memo):
	cur.execute(
		"INSERT INTO expenses "
		"( amount, category, memo, created_at) "
		"VALUES (%s, %s, %s, CURRENT_DATE )",
		(amount, category, memo)
	)
	
	print("amount, category, memo, created_at")
	print(f"{amount}, {category}, {memo}, {datetime.now().strftime('%Y-%m-%d')}")

def get_expenses(cur):
	cur.execute(
		"SELECT * FROM expenses"
	)
	return cur.fetchall()

def get_total(cur):
	cur.execute(
		"SELECT SUM(amount) FROM expenses"
	)
	return cur.fetchall()

def get_summary(cur):
	cur.execute(
		"SELECT category, SUM(amount) from expenses GROUP BY category"
	)
	return cur.fetchall()

def get_month_expenses(cur, month):
	month_pattern = month +"%"
	cur.execute(
		"SELECT * from expenses WHERE created_at::text LIKE %s",
		(month_pattern,)
	)
	return cur.fetchall()

def delete_expense(cur, index):
	cur.execute(
		"DELETE from expenses WHERE id = %s",
		(index,)
	)

def edit_expense(cur, index, new_amount):
	cur.execute(
		"UPDATE expenses set amount = %s WHERE id = %s",
		(new_amount, index)
	)

