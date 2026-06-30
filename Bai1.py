""""
    Khi gọi GET /products/1, vì sao API trả về 404 Not Found? => vì thiếu {}
    Dòng code nào đang khai báo sai Path Parameter? => dòng 17
    Vì sao /products/product_id không phải là Path Parameter? => vì thiếu {}
    Endpoint đúng cần sửa thành gì? => {product_id}
"""

from fastapi import FastAPI, Path

app = FastAPI(
    title="Bai tap",
    description="bai tap"
)
products = [
    {"id": 1, "name": "Laptop Dell", "price": 15000000},
    {"id": 2, "name": "Chuột Logitech", "price": 350000},
    {"id": 3, "name": "Bàn phím cơ", "price": 1200000}
]
@app.get("/products/{product_id}")
async def get_product_detail(product_id: int):
    for product in products:
        if product["id"] == product_id:
            return product

    return {
        "message": "Không tìm thấy sản phẩm"
    }