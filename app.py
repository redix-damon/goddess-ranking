from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
import math
import os  # <--- 新增這行

app = Flask(__name__)
# 設定 SQLite 資料庫檔案名稱
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# 定義資料庫模型 (對應您的需求：名字、照片、分數)
class Character(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)
    image_url = db.Column(db.String(200), nullable=False)
    elo_score = db.Column(db.Float, default=1500.0) # 預設分數 1500

# Elo 計算公式 (物理碩士一定覺得很親切)
def calculate_elo(winner_score, loser_score, k=32):
    # 計算預期勝率
    expected_winner = 1 / (1 + math.pow(10, (loser_score - winner_score) / 400))
    expected_loser = 1 / (1 + math.pow(10, (winner_score - loser_score) / 400))
    
    # 更新分數
    new_winner_score = winner_score + k * (1 - expected_winner)
    new_loser_score = loser_score + k * (0 - expected_loser)
    
    return new_winner_score, new_loser_score

# 1. 首頁：隨機抽出兩位女孩進行投票
@app.route('/')
def index():
    # 從資料庫隨機抓取 2 筆資料
    characters = Character.query.order_by(db.func.random()).limit(2).all()
    if len(characters) < 2:
        return "資料庫中沒有足夠的照片，請先執行 setup_db.py"
    return render_template('index.html', char1=characters[0], char2=characters[1])

# 2. 處理投票結果的邏輯
@app.route('/vote', methods=['POST'])
def vote():
    winner_id = request.form.get('winner_id')
    loser_id = request.form.get('loser_id')
    
    winner = Character.query.get(winner_id)
    loser = Character.query.get(loser_id)
    
    if winner and loser:
        # 計算新分數並更新 (滿足重點 3：自動更新排名)
        winner.elo_score, loser.elo_score = calculate_elo(winner.elo_score, loser.elo_score)
        db.session.commit()
        
    return redirect(url_for('index')) # 投完票自動重新載入首頁

# 3. 排行榜與搜尋功能
@app.route('/ranking')
def ranking():
    # 取得搜尋關鍵字
    search_query = request.args.get('search', '')
    
    # 根據是否有搜尋關鍵字來撈取資料庫
    if search_query:
        # 如果有搜尋，就模糊比對名稱，並依照分數 (elo_rating) 由高到低排序
        characters = Character.query.filter(Character.name.ilike(f'%{search_query}%')).order_by(Character.elo_rating.desc()).all()
    else:
        # 如果沒有搜尋，就直接撈取所有角色，並依照分數由高到低排序
        characters = Character.query.order_by(Character.elo_rating.desc()).all()
        
    return render_template('ranking.html', characters=characters, search_query=search_query)