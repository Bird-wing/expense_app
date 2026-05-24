import psycopg2
#PostgreSQL用pythonライブラリ

conn = psycopg2.connect(
	dbname = "expense_app",
	user = "appuser",
	password = "bard1220wing",
	host = "127.0.0.1"
)

print("接続成功")

#curはcursorカーソルの略。今どこをよんでいるかってこと。cur1, cur2みたいな感じで複数実行ハンドラ管理することも可能
cur = conn.cursor()
#実行ハンドラ
cur.execute(
	"INSERT INTO expenses"
	"( amount, category, memo, created_at)"
	"VALUES ( 800, '医療費', '花粉症薬', CURRENT_DATE )"
)

conn.commit()

#SQL結果取得 tupleで返ってくる

#selectの場合
#cur.execute("SELCET * from expenses")
#rows = cur.fetchall()
#for row in rows:
#	print(row)
#

cur.close()
conn.close()
