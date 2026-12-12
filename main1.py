
from fastapi import FastAPI, Request
from starlette.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from track_order import handle_track_order
from add_to_cart import handle_add_to_cart
from modify_order import handle_modify_order
from billing import handle_billing
from payment import handle_payment, handle_check_payment


app = FastAPI()


# --------------------------------------------------
# CORS configuration
# --------------------------------------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# --------------------------------------------------
# Serve static website files
# --------------------------------------------------

app.mount(
    "/static",
    StaticFiles(directory="static"),
    name="static"
)


# --------------------------------------------------
# Home endpoint
# --------------------------------------------------

@app.get("/")
def home():
    return {
        "message": "FastAPI Webhook for Dialogflow is running!"
    }


# --------------------------------------------------
# Dialogflow webhook
# --------------------------------------------------

@app.post("/webhook")
async def webhook(request: Request):

    data = await request.json()

    intent_name = data.get(
        "queryResult", {}
    ).get("intent", {}).get("displayName")

    print("Incoming intent:", intent_name)

    # Track order
    if intent_name == "Track.order - context:ongoing-order":
        return await handle_track_order(data)

    # Add items to order
    elif intent_name == "Add.Order-context:ongoing-order":
        return await handle_add_to_cart(data)

    # Modify existing order
    elif intent_name == "modify.order - context:ongoing-order":
        return await handle_modify_order(data)

    # Generate bill
    elif intent_name == "show.bill-context:ongoing-order":
        return await handle_billing(data)

    # Generate demo payment QR
    elif intent_name == "payment-context:ongoing-order":
        return await handle_payment(data)

    # Check demo payment status
    elif intent_name == "check.payment.status":
        return await handle_check_payment(data)

    # Fallback response
    else:
        return {
            "fulfillmentText":
                "Sorry, I didn't understand that request."
        }
