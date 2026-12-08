from flask import Flask, render_template

app = Flask(__name__)

products = [
    {
        "id": 1,
        "name": "Wireless Headphone",
        "price": 2590,
        "description": "หูฟังไร้สาย คุณภาพสูง",
        "image": "imges/headphone.png",
        "category": "Accessory",
        "stock": 15,
        "detail": "หูฟังไร้สายพร้อมระบบตัดเสียงรบกวน",
    },
    {
        "id": 2,
        "name": "Laptop ASUS",
        "price": 25900,
        "description": "โน้ตบุ๊กสำหรับทำงาน ประสิทธิภาพสูง",
        "image": "imges/notebook.png",
        "category": "Computer",
        "stock": 20,
        "detail": "โน้ตบุ๊กสำหรับงานเอกสาร งานกราฟิก และการเรียนออนไลน์",
    },
    {
        "id": 3,
        "name": "Smartphone Samsung",
        "price": 18900,
        "description": "สมาร์ทโฟนรุ่นใหม่ กล้องคมชัด",
        "image": "imges/smartphone.png",
        "category": "Mobile",
        "stock": 0,
        "detail": "สมาร์ตโฟนหน้าจอคุณภาพสูง เหมาะสำหรับการใช้งานทั่วไป",
    },
    {
        "id": 4,
        "name": "Smart Watch",
        "price": 3900,
        "description": "นาฬิกาอัจฉริยะ",
        "image": "imges/smartWatch.png",
        "category": "Accessory",
        "stock": 12,
        "detail": "นาฬิกาอัจฉริยะสำหรับติดตามกิจกรรมและสุขภาพ",
    },
]


@app.route("/")
def index():
    return render_template("index.html", products=products)


if __name__ == "__main__":
    app.run()