
import qrcode
import io
import base64
import logging

from decimal import Decimal
from fastapi import APIRouter, Request
from db_helper1 import get_final_bill

router = APIRouter()

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


# --------------------------------------------------
# Generate dynamic QR code
# --------------------------------------------------

def generate_qr(data: str):
    """Generates a QR code as a base64-encoded image."""

    qr = qrcode.make(data)
    buffered = io.BytesIO()
    qr.save(buffered, format="PNG")

    qr_base64 = base64.b64encode(
        buffered.getvalue()
    ).decode()

    return f"data:image/png;base64,{qr_base64}"


# --------------------------------------------------
# Normalize Dialogflow parameters
# --------------------------------------------------

def normalize_parameter(value):
    """Handles single-value Dialogflow list parameters."""

    if isinstance(value, list):
        return value[0] if len(value) == 1 else None

    return value


def extract_order_id(data: dict):
    """Extracts and validates an order ID."""

    query_result = data.get("queryResult", {})
    parameters = query_result.get("parameters", {})

    order_id = normalize_parameter(
        parameters.get("order_id")
    )

    # Check Dialogflow contexts if required
    if order_id in (None, ""):
        for context in query_result.get("outputContexts", []):
            context_parameters = context.get("parameters", {})

            order_id = normalize_parameter(
                context_parameters.get("order_id")
            )

            if order_id not in (None, ""):
                break

    try:
        number = Decimal(str(order_id))

        if not number.is_finite():
            return None

        if number != int(number):
            return None

        order_id = int(number)

        if not 1000 <= order_id <= 1100:
            return None

        return order_id

    except (ValueError, TypeError, ArithmeticError):
        return None


# --------------------------------------------------
# Retrieve payable amount from MySQL
# --------------------------------------------------

def get_payable_amount(order_id):
    """Calculates the payable amount from stored bill records."""

    bill = get_final_bill(order_id)

    if not isinstance(bill, list) or not bill:
        return None

    try:
        amount = sum(
            (
                Decimal(str(item["final_price"]))
                for item in bill
            ),
            Decimal("0.00")
        )

        if not amount.is_finite() or amount <= 0:
            return None

        return amount

    except (ValueError, TypeError, ArithmeticError, KeyError):
        return None


# --------------------------------------------------
# Handle demo payment
# --------------------------------------------------

@router.post("/payment")
async def handle_payment(data: dict):
    """Handles demo payments and generates dynamic QR codes."""

    parameters = data.get(
        "queryResult", {}
    ).get("parameters", {})

    order_id = extract_order_id(data)

    if order_id is None:
        return {
            "fulfillmentText":
                "Please provide a valid Order ID."
        }

    method = normalize_parameter(
        parameters.get("payment_method", "")
    )

    method = str(method or "").strip().lower()
    method = method.replace("\u00a0", " ")

    # Validate payment method
    if method in ("google pay", "googlepay", "gpay"):
        payment_method = "Google Pay"

    elif method in ("phonepe", "phone pe"):
        payment_method = "PhonePe"

    elif method in ("cash", "cash on delivery", "cod"):
        payment_method = "Cash"

    else:
        return {
            "fulfillmentText":
                "Please choose Google Pay, PhonePe or Cash."
        }

    # Fetch payable amount from MySQL
    amount = get_payable_amount(order_id)

    if amount is None:
        return {
            "fulfillmentText":
                f"No valid bill found for Order ID {order_id}."
        }

    # Cash on Delivery demonstration
    if payment_method == "Cash":
        return {
            "fulfillmentText": (
                "Cash on Delivery - Demo\n"
                f"Order ID: {order_id}\n"
                f"Amount: ₹{amount:.2f}\n"
                "No real payment required."
            )
        }

    # Generate safe demo QR data
    demo_data = (
        "JSN FOOD - DEMO PAYMENT\n"
        f"Order ID: {order_id}\n"
        f"Amount: INR {amount:.2f}\n"
        f"Method: {payment_method}\n"
        "NO REAL PAYMENT"
    )

    qr_code = generate_qr(demo_data)

    logger.info(
        "Demo QR generated for Order ID %s",
        order_id
    )

    # Display QR inside Dialogflow Messenger
    return {
        "fulfillmentMessages": [
            {
                "payload": {
                    "richContent": [[
                        {
                            "type": "info",
                            "title": (
                                f"{payment_method} - Demo Payment"
                            ),
                            "subtitle": (
                                f"Order ID: {order_id}\n"
                                f"Amount: ₹{amount:.2f}\n"
                                "No real payment required."
                            )
                        },
                        {
                            "type": "image",
                            "rawUrl": qr_code,
                            "accessibilityText":
                                "Demo Payment QR Code"
                        },
                        {
                            "type": "button",
                            "icon": {
                                "type": "check_circle",
                                "color": "#4CAF50"
                            },
                            "text": "Check Demo Payment Status",
                            "event": {
                                "name": "check_payment_status",
                                "languageCode": "en",
                                "parameters": {
                                    "order_id": order_id
                                }
                            }
                        }
                    ]]
                }
            }
        ]
    }


# --------------------------------------------------
# Disable real payment callbacks
# --------------------------------------------------

@router.post("/webhook/payment", status_code=403)
async def handle_payment_webhook(request: Request):
    """Disables real payment callbacks in demo mode."""

    return {
        "message":
            "Real payments are disabled in demo mode."
    }


# --------------------------------------------------
# Check demo payment status
# --------------------------------------------------

@router.post("/check_payment")
async def handle_check_payment(data: dict):
    """Displays demo payment status."""

    order_id = extract_order_id(data)

    if order_id is None:
        return {
            "fulfillmentText":
                "Please provide a valid Order ID."
        }

    amount = get_payable_amount(order_id)

    if amount is None:
        return {
            "fulfillmentText":
                f"No valid bill found for Order ID {order_id}."
        }

    return {
        "fulfillmentText": (
            "Demo Payment Status\n"
            f"Order ID: {order_id}\n"
            f"Amount: ₹{amount:.2f}\n"
            "Status: Demo Only\n"
            "No real financial transaction has been processed.\n"
            "Thank you for exploring JSN FOOD!"
        )
    }
