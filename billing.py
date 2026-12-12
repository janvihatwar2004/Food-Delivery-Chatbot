from fastapi import APIRouter
from fastapi.responses import JSONResponse
from db_helper1 import get_final_bill

router = APIRouter()


@router.post("/billing")
async def handle_billing(data: dict):
    """Formats and displays the bill based on order ID received from Dialogflow."""

    # ✅ Extract order_id from queryResult.parameters or outputContexts
    order_id = data.get("queryResult", {}).get("parameters", {}).get("order_id")

    if not order_id:
        output_contexts = data.get("queryResult", {}).get("outputContexts", [])
        for context in output_contexts:
            parameters = context.get("parameters", {})
            if "order_id" in parameters:
                order_id = parameters["order_id"]
                break

    if not order_id:
        return JSONResponse(content={"fulfillmentText": "❌ Order ID is missing. Please provide a valid order ID."})

    # Handle Dialogflow order ID list
    if isinstance(order_id, list):
        if len(order_id) != 1:
            return JSONResponse(content={
                "fulfillmentText": "Please provide one valid Order ID."
            })
        order_id = order_id[0]

    order_id = str(order_id).strip()

    # ✅ Fetch bill details from the database
    bill_data = get_final_bill(order_id)

    if isinstance(bill_data, dict) and "error" in bill_data:
        return JSONResponse(content={"fulfillmentText": bill_data["error"]})

    if not bill_data:
        return JSONResponse(content={"fulfillmentText": f"📝 No items found for Order {order_id}."})

    # ✅ Format Bill
    bill_lines = []
    total_amount = 0
    total_tax = 0
    total_discount = 0
    final_amount = 0

    for item in bill_data:
        item_name = item["item_name"]
        quantity = item["quantity"]
        price_per_item = item["price_per_item"]
        final_price = item["final_price"]

        total_amount += item["total_price"]
        total_tax += item["tax_amount"]
        total_discount += item["discount_amount"]
        final_amount += final_price

        bill_lines.append(f"➡️  {item_name}  :  {quantity} x ₹{price_per_item:.2f}  =  ₹{final_price:.2f}\n\n")

        # ✅ Construct Properly Formatted Bill Response for Dialogflow
    formatted_bill = (
            f"🧾FINAL BILL FOR ORDER:- {order_id}\n\n"
            f"===========================\n\n"
            + "\n\n".join(bill_lines) +
            f"\n\n========================\n\n"
            f"💰 TOTAL AMOUNT: ₹{total_amount:.2f}\n"
            f"──────────────────────\n"
            f"🛒 TAX: ₹{total_tax:.2f}\n\n"
            f"──────────────────────\n"
            f"🎉 DISCOUNT: ₹{total_discount:.2f}\n\n"
            f"──────────────────────\n"
            f"💵 FINAL PAYABLE: ₹{final_amount:.2f}\n\n"
            f"===========================\n\n"
            f"💰 PAYMENT OPTIONS:\n\n"
            f"──────────────────────\n"
            f"1️⃣ Cash 💵\n\n"
            f"──────────────────────\n"
            f"2️⃣ UPI (PhonePe) 📱\n\n"
            f"──────────────────────\n"
            f"3️⃣ Google Pay 🏦\n\n"
            f"──────────────────────\n"
            f"✅ Please choose a payment method!\n\n"
            f"**************************************\n"
            f"🛒 DO WANT TO TRACK YOUR ORDER? Say 'Track order'!"
    )

    return JSONResponse(content={"fulfillmentText": formatted_bill})