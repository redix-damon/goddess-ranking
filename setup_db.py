from app import app, db, Character

# 這裡改為使用您放在 static/images/ 資料夾下的圖片路徑
# 請確保檔名 (例如 xiaoya.jpg) 與您實際複製過去的圖片檔名完全一致
new_girls = [
    {"name": "Ailsa", "image_url": "/static/images/Ailsa.jpg"},
    {"name": "Alison", "image_url": "/static/images/Alison.jpg"},
    {"name": "Bonnie", "image_url": "/static/images/Bonnie.jpg"},
    {"name": "Bridget", "image_url": "/static/images/Bridget.jpg"},
    {"name": "Caitlin", "image_url": "/static/images/Caitlin.jpg"},
    {"name": "Catriona", "image_url": "/static/images/Catriona.jpg"},
    {"name": "Davina", "image_url": "/static/images/Davina.jpg"},
    {"name": "Eilidh", "image_url": "/static/images/Eilidh.jpg"},
    {"name": "Elspeth", "image_url": "/static/images/Elspeth.jpg"},
    {"name": "Fiona", "image_url": "/static/images/Fiona.jpg"},
    {"name": "Gail", "image_url": "/static/images/Gail.jpg"},
    {"name": "Heather", "image_url": "/static/images/Heather.jpg"},
    {"name": "Isla", "image_url": "/static/images/Isla.jpg"},
    {"name": "Jean", "image_url": "/static/images/Jean.jpg"},
    {"name": "Kenna", "image_url": "/static/images/Kenna.jpg"},
    {"name": "Kirsty", "image_url": "/static/images/Kirsty.jpg"},
    {"name": "Lesley", "image_url": "/static/images/Lesley.jpg"},
    {"name": "Mairi", "image_url": "/static/images/Mairi.jpg"},
    {"name": "Morag", "image_url": "/static/images/Morag.jpg"},
    {"name": "Nessa", "image_url": "/static/images/Nessa.jpg"},
    {"name": "Orla", "image_url": "/static/images/Orla.jpg"},
    {"name": "Paisley", "image_url": "/static/images/Paisley.jpg"},
    {"name": "Quinn", "image_url": "/static/images/Quinn.jpg"},
    {"name": "Rhona", "image_url": "/static/images/Rhona.jpg"},
    {"name": "Shona", "image_url": "/static/images/Shona.jpg"},
    {"name": "Skye", "image_url": "/static/images/Skye.jpg"},
    {"name": "Zara", "image_url": "/static/images/Zara.jpg"},
    {"name": "Yvonne", "image_url": "/static/images/Yvonne.jpg"},
    {"name": "Tara", "image_url": "/static/images/Tara.jpg"},
    {"name": "Una", "image_url": "/static/images/Una.jpg"},
    {"name": "Valerie", "image_url": "/static/images/Valerie.jpg"},
    {"name": "Wilma", "image_url": "/static/images/Wilma.jpg"}
]

with app.app_context():
    db.create_all() # 確保資料庫已建立
    
    for girl in new_girls:
        # 檢查是否已經存在，避免重複加入
        exists = Character.query.filter_by(name=girl['name']).first()
        if not exists:
            new_char = Character(name=girl['name'], image_url=girl['image_url'])
            db.session.add(new_char)
            print(f"已新增: {girl['name']}")
            
    db.session.commit()
    print("資料庫更新完成！")