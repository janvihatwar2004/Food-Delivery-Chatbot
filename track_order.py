from fastapi import APIRouter
from fastapi.responses import JSONResponse
from db_helper1 import get_order_status

router = APIRouter()

@router.post("/track_order")
async def handle_track_order(payload: dict):
    """Handles the track_order intent."""
    try:
        parameters = payload.get('queryResult', {}).get('parameters', {})
        query_text = payload.get('queryResult', {}).get('queryText', '').lower()

        print("📩 Incoming payload:", payload)
        print("🔍 Extracted parameters:", parameters)

        # Extract order_id and handle list case
        order_id = parameters.get("order_id")

        if isinstance(order_id, list) and order_id:  # If it's a list, get the first value
            order_id = order_id[0]

        if not order_id:
            # Try to get order_id from outputContexts
            order_id = extract_order_id_from_contexts(payload.get("queryResult", {}).get("outputContexts", []))

        # Ensure order_id is now a valid string/int
        if not order_id:
            return JSONResponse(content={"fulfillmentText": "❌ Please provide a valid order ID to track your order."})

        # Call function to track order
        return track_order(order_id)

    except Exception as e:
        print("❌ Exception in handle_track_order:", e)
        return JSONResponse(content={"fulfillmentText": f"An error occurred: {str(e)}"})


def track_order(order_id):
    """Fetches and returns order tracking details."""
    try:
        # Ensure order_id is string or integer
        order_id = str(order_id).strip()

        # Fetch order status from the database
        order_status = get_order_status(order_id)

        if order_status.get("error"):
            return JSONResponse(content={"fulfillmentText": "⚠️ Unable to track order. Please try again later."})

        # Format response message
        fulfillment_text = (
            f"📦 ✅Order Status: {order_status['status']}\n"
            f"────────────────────\n"
            f"⏳ Estimated Delivery Time: {order_status['estimated_time']} minutes\n"
        )
        return JSONResponse(content={"fulfillmentText": fulfillment_text})

    except Exception as e:
        print("❌ Exception in track_order:", e)
        return JSONResponse(content={"fulfillmentText": f"An error occurred: {str(e)}"})


def extract_order_id_from_contexts(output_contexts):
    """Extracts order_id from outputContexts if available."""
    try:
        for context in output_contexts:
            parameters = context.get("parameters", {})
            order_id = parameters.get("order_id")

            if isinstance(order_id, list) and order_id:  # Handle list case
                order_id = order_id[0]

            if order_id:  # Return as soon as we find a valid ID
                return order_id
    except Exception as e:
        print("❌ Exception in extract_order_id_from_contexts:", e)

    return None  # Return None if no order_id is found
