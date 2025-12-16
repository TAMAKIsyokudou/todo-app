import os
import psycopg2
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# データベース接続情報の取得
DATABASE_URL = os.environ.get('DATABASE_URL')

def get_db_connection():
    conn = psycopg2.connect(DATABASE_URL)
    return conn

# 起動時にテーブルを作成 (DBAの役割: Create Table)
def init_db():
    conn = get_db_connection()
    cur = conn.cursor()
    # tasksテーブルがなければ作る
    cur.execute('''
        CREATE TABLE IF NOT EXISTS tasks (
            id SERIAL PRIMARY KEY,
            content TEXT NOT NULL
        );
    ''')
    conn.commit()
    cur.close()
    conn.close()

# アプリ起動時にDB初期化を実行
# ※注意: 実際の開発では起動を待つ処理が必要ですが、簡易化のためここでtryします
try:
    init_db()
except:
    pass # 初回起動時はDBの立ち上がりが間に合わないことがあるため

# 1. Read (一覧表示)
@app.route('/')
def index():
    try:
        init_db() # 念の為ここでも実行
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute('SELECT * FROM tasks;')
        todos = cur.fetchall()
        cur.close()
        conn.close()
        return render_template('index.html', todos=todos)
    except Exception as e:
        return f"DB接続エラー: {e}"

# 2. Create (追加)
@app.route('/add', methods=['POST'])
def add():
    content = request.form['content']
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute('INSERT INTO tasks (content) VALUES (%s)', (content,))
    conn.commit()
    cur.close()
    conn.close()
    return redirect(url_for('index'))

# 3. Delete (削除)
@app.route('/delete/<int:id>', methods=['POST'])
def delete(id):
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute('DELETE FROM tasks WHERE id = %s', (id,))
    conn.commit()
    cur.close()
    conn.close()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)