from fastapi import APIRouter
from fastapi.responses import JSONResponse
from db_helper1 import add_to_existing_order, remove_from_existing_order, confirm_order

router = APIRouter()

@router.post("/modifyorder")
async def handle_modify_order(data: dict):
    try:
        parameters = data.get("queryResult", {}).get("parameters", {})

        # Normalize keys to lowercase for consistency
        parameters_lower = {key.lower(): value for key, value in parameters.items()}

        # Extract order_id from context
        order_id = None
        output_contexts = data["queryResult"].get("outputContexts", [])
        for context in output_contexts:
            if "parameters" in context and "order_id" in context["parameters"]:
                order_id = context["parameters"]["order_id"]
                if isinstance(order_id, list) and len(order_id) > 0:
                    order_id = order_id[0]
                try:
                    order_id = int(order_id)
                except (ValueError, TypeError):
                    order_id = None
                break

        if not order_id:
            return JSONResponse(content={"fulfillmentText": "Error: No valid order ID detected. Please provide your order ID."})

        # Extract modification type
        action = parameters_lower.get("modification_type", "").lower()

        # Extract numbers (quantities)
        numbers = parameters_lower.get("number", [])
        try:
            numbers = [int(num) for num in numbers]
        except ValueError:
            return JSONResponse(content={"fulfillmentText": "Invalid quantity detected. Please enter numbers only."})

        # Extract food items from multiple categories
        food_categories = [
            "desserts", "chutney", "beverages", "sweets", "fast-food", "curry", "soup", "roti",
            "veggies", "thali", "paratha", "south-indian", "italian-cuisine", "chinese", "rice"
        ]

        food_list = []
        for category in food_categories:
            category_lower = category.lower()
            items = parameters_lower.get(category_lower, [])

            if isinstance(items, list):
                food_list.extend([item.strip().lower() for item in items if item.strip()])  # ✅ Remove empty items
            elif isinstance(items, str) and items.strip():
                food_list.append(items.strip().lower())

        # Ensure the number of quantities matches food_list length
        if len(numbers) < len(food_list):
            numbers.extend([1] * (len(food_list) - len(numbers)))  # ✅ Default missing quantities to 1
        elif len(numbers) > len(food_list):
            return JSONResponse(content={
                "fulfillmentText": "Mismatch between items and quantities. Please ensure each item has a quantity."})

        # Validation: Ensure items and quantities match
        if action == "add":
            if not food_list:
                return JSONResponse(content={"fulfillmentText": "No food items provided to add. Please specify the items."})
            if not numbers:
                # Default quantity to 1 if numbers are missing
                numbers = [1] * len(food_list)
            elif len(food_list) > len(numbers):
                # If fewer numbers than items, repeat the last number for remaining items
                numbers.extend([numbers[-1]] * (len(food_list) - len(numbers)))
            elif len(food_list) < len(numbers):
                return JSONResponse(content={
                    "fulfillmentText": "Mismatch between items and quantities. Please ensure each item has a quantity."})

            # Convert to dictionary
            order_dict = {item: qty for item, qty in zip(food_list, numbers)}
            update_result = add_to_existing_order(order_id, order_dict)

        elif action == "remove":
            if not food_list:
                return JSONResponse(content={"fulfillmentText": "No items specified to remove."})
            if not numbers:
                return JSONResponse(content={"fulfillmentText": "No quantity specified for removal."})

            update_result = remove_from_existing_order(order_id, food_list, numbers)  # ✅ Fixed (removed duplicate call)

            if isinstance(update_result, dict) and "error" in update_result:
                return JSONResponse(content={"fulfillmentText": update_result["error"]})

            removed_items = ", ".join([f"{qty} {item}" for item, qty in zip(food_list, numbers)])
            return JSONResponse(
                content={"fulfillmentText": f"✅ Successfully removed {removed_items} from order {order_id}🎉."
                                            f"Do you want anything else?(remove/add/confirm order)"})

        elif action == "confirm":
            update_result = confirm_order(order_id)

            if isinstance(update_result, dict) and "error" in update_result:
                return JSONResponse(content={"fulfillmentText": update_result["error"]})

            return JSONResponse(content={"fulfillmentText": f"✅ Order {order_id} confirmed successfully🎉!"
                                                            f" 🛒Do you want to checkout💳? Say 'Show bill'🧾"
                                         })  # ✅ Added formatted confirmation response

        else:
            return JSONResponse(content={"fulfillmentText": "Invalid modification request. Please specify add, remove, or confirm."})

        # Handle errors from DB functions
        if isinstance(update_result, dict) and "error" in update_result:
            return JSONResponse(content={"fulfillmentText": update_result["error"]})

        return JSONResponse(content={"fulfillmentText": update_result.get("message", "Order updated successfully.")})

    except Exception as e:
        print("❌ Exception in handle_modify_order:", e)
        return JSONResponse(content={"fulfillmentText": f"Error: {repr(e)}"})
