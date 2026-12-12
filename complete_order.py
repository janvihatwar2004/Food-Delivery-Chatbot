from fastapi import APIRouter
from fastapi.responses import JSONResponse
from db_helper1 import get_db_connection
import datetime

router = APIRouter()


@router.post("/complete_order")
async def handle_complete_order(payload: dict):
    conn = None
    cursor = None

    try:
        # Extract order_id, checking both parameters and outputContexts
        order_id = payload.get("queryResult", {}).get("parameters", {}).get("order_id")

        if not order_id:
            output_contexts = payload.get("queryResult", {}).get("outputContexts", [])
            for context in output_contexts:
                order_id = context.get("parameters", {}).get("order_id")
                if order_id:
                    break

        if not order_id:
            return {"fulfillmentText": "❌ Please provide a valid order ID."}

        conn = get_db_connection()
        cursor = conn.cursor()

        # Check if the order exists
        cursor.execute("SELECT status FROM Track_Order WHERE order_id = %s", (order_id,))
        order = cursor.fetchone()

        if not order:
            return JSONResponse(content={"fulfillmentText": "❌ Order ID not found."})

        if order[0] == "Delivered":
            return JSONResponse(content={"fulfillmentText": "✅ Order is already marked as Delivered."})

        # Update order status to 'Delivered' and set delivered_time
        delivered_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        cursor.execute("UPDATE Track_Order SET status = %s, delivered_time = %s WHERE order_id = %s",
                       ("Delivered", delivered_time, order_id))
        conn.commit()

        return JSONResponse(
            content={"fulfillmentText": f"✅ Order {order_id} has been successfully marked as Delivered."})

    except Exception as e:
        return JSONResponse(content={"fulfillmentText": f"⚠️ Error processing your request: {str(e)}"})

    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()