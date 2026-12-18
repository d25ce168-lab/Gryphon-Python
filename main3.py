
# ============================================================
# PROJECT 1: ONLINE FOOD ORDERING SYSTEM (main3.py)
# ============================================================

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import List, Literal


# ============================================================
# 1. CREATE FASTAPI APPLICATION
# ============================================================

app = FastAPI(
    title="Online Food Ordering System",
    description="Beginner Friendly FastAPI Project",
    version="1.0"
)


# ============================================================
# 2. PYDANTIC MODELS
# ============================================================

class Food(BaseModel):
    name: str = Field(min_length=2)
    category: str = Field(min_length=2)
    price: float = Field(gt=0)
    available: bool = True


class OrderItem(BaseModel):
    food_id: int
    quantity: int = Field(gt=0)


class OrderRequest(BaseModel):
    customer_name: str = Field(min_length=2)
    items: List[OrderItem] = Field(min_length=1)


class OrderStatus(BaseModel):
    status: Literal[
        "Placed",
        "Preparing",
        "Out for Delivery",
        "Delivered"
    ]


# ============================================================
# 3. FOOD DATABASE
# ============================================================

foods = [
    {
        "id": 1,
        "name": "Pizza",
        "category": "Fast Food",
        "price": 250,
        "available": True
    },
    {
        "id": 2,
        "name": "Burger",
        "category": "Fast Food",
        "price": 120,
        "available": True
    },
    {
        "id": 3,
        "name": "Veg Thali",
        "category": "Indian",
        "price": 180,
        "available": True
    }
]


# ============================================================
# 4. ORDER DATABASE
# ============================================================

orders = []

next_order_id = 1


# ============================================================
# 5. HOME API
# ============================================================

@app.get("/")
def home():

    return {
        "message": "Welcome to Online Food Ordering System",
        "application": "FastAPI",
        "status": "Running"
    }


# ============================================================
# 6. GET ALL FOOD ITEMS
# ============================================================

@app.get("/foods")
def get_foods():

    return foods


# ============================================================
# 7. GET FOOD BY CATEGORY
# ============================================================

@app.get("/foods/search")
def search_food(category: str):

    result = [
        food for food in foods
        if food["category"].lower() == category.lower()
    ]

    return result


# ============================================================
# 8. SEARCH FOOD BY NAME
# ============================================================

@app.get("/foods/search-name")
def search_food_by_name(name: str):

    result = [
        food for food in foods
        if name.lower() in food["name"].lower()
    ]

    return result


# ============================================================
# 9. GET AVAILABLE FOOD
# ============================================================

@app.get("/foods/available")
def available_food():

    result = [
        food for food in foods
        if food["available"] is True
    ]

    return result


# ============================================================
# 10. GET FOOD BY ID
# ============================================================

@app.get("/foods/{food_id}")
def get_food(food_id: int):

    for food in foods:
        if food["id"] == food_id:
            return food

    raise HTTPException(
        status_code=404,
        detail="Food item not found"
    )


# ============================================================
# 11. ADD NEW FOOD (POST)
# ============================================================

@app.post("/foods", status_code=201)
def add_food(food: Food):

    new_id = max(
        (item["id"] for item in foods),
        default=0
    ) + 1

    new_food = {
        "id": new_id,
        **food.model_dump()
    }

    foods.append(new_food)

    return {
        "message": "Food added successfully",
        "data": new_food
    }


# ============================================================
# 12. UPDATE FOOD (PUT)
# ============================================================

@app.put("/foods/{food_id}")
def update_food(food_id: int, updated_food: Food):

    for index, food in enumerate(foods):

        if food["id"] == food_id:

            foods[index] = {
                "id": food_id,
                **updated_food.model_dump()
            }

            return {
                "message": "Food updated successfully",
                "data": foods[index]
            }

    raise HTTPException(
        status_code=404,
        detail="Food item not found"
    )


# ============================================================
# 13. DELETE FOOD (DELETE)
# ============================================================

@app.delete("/foods/{food_id}")
def delete_food(food_id: int):

    for index, food in enumerate(foods):

        if food["id"] == food_id:

            deleted = foods.pop(index)

            return {
                "message": "Food deleted successfully",
                "data": deleted
            }

    raise HTTPException(
        status_code=404,
        detail="Food item not found"
    )


# ============================================================
# 14. PLACE NEW ORDER (POST)
# ============================================================

@app.post("/orders", status_code=201)
def place_order(order: OrderRequest):

    global next_order_id

    order_items = []
    total_price = 0

    for item in order.items:

        selected_food = None

        for food in foods:

            if food["id"] == item.food_id:
                selected_food = food
                break

        if selected_food is None:
            raise HTTPException(
                status_code=404,
                detail=f"Food ID {item.food_id} not found"
            )

        if not selected_food["available"]:
            raise HTTPException(
                status_code=400,
                detail=f"{selected_food['name']} is not available"
            )

        subtotal = selected_food["price"] * item.quantity

        total_price += subtotal

        order_items.append({
            "food_id": item.food_id,
            "name": selected_food["name"],
            "quantity": item.quantity,
            "price": selected_food["price"],
            "subtotal": subtotal
        })

    new_order = {
        "order_id": next_order_id,
        "customer_name": order.customer_name,
        "items": order_items,
        "total_price": total_price,
        "status": "Placed"
    }

    orders.append(new_order)

    next_order_id += 1

    return {
        "message": "Order placed successfully",
        "data": new_order
    }


# ============================================================
# 15. GET ALL ORDERS (GET)
# ============================================================

@app.get("/orders")
def get_orders():

    return orders


# ============================================================
# 16. GET ORDER BY ID (GET)
# ============================================================

@app.get("/orders/{order_id}")
def get_order(order_id: int):

    for order in orders:

        if order["order_id"] == order_id:
            return order

    raise HTTPException(
        status_code=404,
        detail="Order not found"
    )


# ============================================================
# 17. UPDATE ORDER STATUS (PUT)
# ============================================================

@app.put("/orders/{order_id}/status")
def update_order_status(
    order_id: int,
    new_status: OrderStatus
):

    for order in orders:

        if order["order_id"] == order_id:

            order["status"] = new_status.status

            return {
                "message": "Order status updated successfully",
                "data": order
            }

    raise HTTPException(
        status_code=404,
        detail="Order not found"
    )


# ============================================================
# END OF PROJECT
# ============================================================
