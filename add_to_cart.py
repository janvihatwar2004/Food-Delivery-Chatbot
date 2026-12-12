from fastapi import APIRouter
from fastapi.responses import JSONResponse
from db_helper1 import update_order, store_order_id
import random

router = APIRouter()

@router.post("/addtocart")
async def handle_add_to_cart(data: dict):
    try:
        parameters = data.get("queryResult", {}).get("parameters", {})
        parameters_lower = {key.lower(): value for key, value in parameters.items()}

        # Extract ordered item list and quantities
        food_items = []
        numbers = parameters_lower.get("number", [])

        if not isinstance(numbers, list) or not all(isinstance(n, (int, float)) for n in numbers):
            return JSONResponse(content={"fulfillmentText": "Invalid quantity detected. Please enter numbers only."})

        # Define categories (same as in Dialogflow)
        food_categories = [
            "desserts", "chutney", "beverages", "sweets", "fast-food", "curry", "soup", "roti",
            "veggies", "thali", "parathas", "south-indian", "italian-cuisine", "chinese", "rice"
        ]

        # Extract items while preserving order
        for category in food_categories:
            items = parameters_lower.get(category, [])
            if isinstance(items, list):
                food_items.extend(items)
            elif isinstance(items, str):
                food_items.append(items)

        # 🛠 Debugging Output
        print("📝 Extracted Food Items (in order):", food_items)
        print("🔢 Extracted Quantities:", numbers)

        # Validate extracted items & quantities
        if not food_items or not numbers:
            return JSONResponse(content={"fulfillmentText": "Error: No valid items or quantities provided."})

        if len(food_items) != len(numbers):
            return JSONResponse(content={"fulfillmentText": "Mismatch between food items and quantities. Please try again."})

        # Create order list while maintaining input order
        order_items = [(food, qty) for food, qty in zip(food_items, numbers)]

        print("✅ Final Ordered Items (Maintained Order):", order_items)

        # Extract order ID from context
        order_id = None
        session_path = data["session"]
        output_contexts = data["queryResult"].get("outputContexts", [])

        for context in output_contexts:
            if "parameters" in context and "order_id" in context["parameters"]:
                order_id = context["parameters"]["order_id"]
                if isinstance(order_id, list):
                    order_id = order_id[0]
                try:
                    order_id = int(order_id)
                except ValueError:
                    order_id = None
                break

        # Generate new order ID if not found
        if not order_id:
            order_id = random.randint(1000, 1100)
            store_order_id(order_id)

        print(f"🆔 Order ID: {order_id}")

        # Update order in the database
        order_dict = {item: qty for item, qty in order_items}
        update_result = update_order(order_id, order_dict)

        if isinstance(update_result, dict) and "error" in update_result:
            return JSONResponse(content={"fulfillmentText": update_result["error"]})

        # Preserve user-input order in the response
        order_text = ", ".join([f"{qty} {item}" for item, qty in order_items])

        return JSONResponse(content={
            "fulfillmentText": f"🎉Your order has been placed Successfully ✅! "
                               f"────────────────────\n"
                               f"📦Order ID: {order_id}🆔. "
                               f"────────────────────\n"
                               f"📝Items: {order_text}🍕🥗🍔. "
                               f"─────────────────────\n"
                               f"🤔Do you want anything else? (remove/add/confirm order)",
            "outputContexts": [
                {
                    "name": f"{session_path}/contexts/ongoing-order",
                    "lifespanCount": 5,
                    "parameters": {"order_id": order_id}
                }
            ]
        })

    except Exception as e:
        print("❌ Exception in handle_add_to_cart:", e)
        return JSONResponse(content={"fulfillmentText": f"Error: {repr(e)}"})


