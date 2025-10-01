from flask import Flask, request, jsonify

app = Flask(__name__)

# پایگاه داده موقت
items = [
    {"id": 1, "name": "item 1", "description": "this is item 1"},
    {"id": 2, "name": "item 2", "description": "this is item 2"}
]

# ۱. مسیر اصلی
@app.route("/")
def home():
    return "Welcome to the simple REST API!"

# ۲. دریافت تمام آیتم‌ها
@app.route("/items", methods=["GET"])
def get_all_items():  # تغییر نام تابع برای جلوگیری از تداخل
    return jsonify(items)

# ۳. دریافت یک آیتم خاص بر اساس ID
@app.route("/items/<int:item_id>", methods=["GET"])
def get_item(item_id): # تغییر نام تابع
    item = next((item for item in items if item["id"] == item_id), None)
    if item is None: # اصلاح شرط
        return jsonify({"error": "Item not found"}), 404
    return jsonify(item)

# ۴. ایجاد یک آیتم جدید
@app.route("/items", methods=["POST"]) # استفاده از /items به جای /item برای هماهنگی
def create_item():
    if not request.json or "name" not in request.json:
        return jsonify({"error": "Missing name in request body"}), 400 # کد خطا به 400 تغییر کرد
    
    new_item = {
        "id": items[-1]["id"] + 1 if items else 1,
        "name": request.json["name"],
        # استفاده از .get برای جلوگیری از خطا اگر description ارسال نشود
        "description": request.json.get("description", "") 
    }
    items.append(new_item)
    # برگرداندن آیتم جدید با کد 201 Created بهتر است
    return jsonify(new_item), 201

# ۵. به‌روزرسانی یک آیتم موجود
@app.route("/items/<int:item_id>", methods=["PUT", "PATCH"]) # استفاده از متد صحیح
def update_item(item_id):
    item = next((item for item in items if item["id"] == item_id), None)
    if item is None:
        return jsonify({"error": "Item not found"}), 404
    
    # استفاده از .get برای اینکه فقط فیلدهای ارسال شده آپدیت شوند
    item["name"] = request.json.get("name", item["name"])
    item["description"] = request.json.get("description", item["description"])
    return jsonify(item)

# ۶. حذف یک آیتم
@app.route("/items/<int:item_id>", methods=["DELETE"])
def delete_item(item_id):
    # 'global' به ابتدای تابع منتقل شد
    global items

    # حالا می‌توانید از متغیر استفاده کنید
    item_exists = any(item for item in items if item["id"] == item_id)
    if not item_exists:
        return jsonify({"error": "Item not found"}), 404

    items = [item for item in items if item["id"] != item_id]
    return jsonify({"result": "Item successfully deleted"})

if __name__ == "__main__":
    app.run(debug=True)