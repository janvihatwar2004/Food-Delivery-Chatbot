import mysql.connector
from mysql.connector import Error
from decimal import Decimal
import qrcode
import os


DB_CONFIG = {
    "host": os.getenv("CHATBOT_DB_HOST", "127.0.0.1"),
    "port": int(os.getenv("CHATBOT_DB_PORT", "3306")),
    "user": os.getenv("CHATBOT_DB_USER", "chatbot_user"),
    "password": os.environ["CHATBOT_DB_PASSWORD"],
    "database": os.getenv("CHATBOT_DB_NAME", "fooditem_db")
}

QR_CODE_DIR = "static/qrcodes/"
os.makedirs(QR_CODE_DIR, exist_ok=True)  # Ensure the directory exists

def get_db_connection():
    """Establishes and returns a database connection."""
    try:
        connection = mysql.connector.connect(**DB_CONFIG)
        connection.autocommit = True  # ✅ Ensure auto-commit is enabled
        print("[DEBUG] Database connection successful.")  # 🔎 Debug
        return connection
    except Error as err:
        print(f"[ERROR] Database connection failed: {err}")  # 🔎 Debug
        return {"error": f"Database connection failed: {err}"}



def get_order_status(order_id):
    """Fetches order status and estimated delivery time from the track_order table."""
    connection = get_db_connection()

    if isinstance(connection, dict) and "error" in connection:
        return connection  # Return connection error directly

    try:
        cursor = connection.cursor(dictionary=True)

        # Fetch both order status and estimated_time
        query = "SELECT status, estimated_time FROM track_order WHERE order_id = %s"
        cursor.execute(query, (order_id,))
        result = cursor.fetchone()

        if result:
            return {
                "status": result["status"],
                "estimated_time": result.get("estimated_time", "Not Available")  # Default if NULL
            }
        else:
            return {"error": f"⚠️ Order ID {order_id} not found."}

    except mysql.connector.Error as err:
        return {"error": f"❌ Database error: {err}"}

    finally:
        cursor.close()
        connection.close()


def store_order_id(order_id):
    """Ensures order_id exists in track_order before adding food items."""
    if not (1000 <= order_id <= 1100):
        return {"error": "Order ID must be between 1000 and 1100."}

    connection = get_db_connection()
    if isinstance(connection, dict) and "error" in connection:
        print("[ERROR] Database connection failed.")  # 🔎 Debug
        return connection

    try:
        cursor = connection.cursor()

        # ✅ Ensure order_id exists in track_order (fix FK error)
        cursor.execute("SELECT order_id FROM track_order WHERE order_id = %s", (order_id,))
        result = cursor.fetchone()
        print(f"[DEBUG] Checking if Order ID {order_id} exists in track_order: {result}")

        if not result:
            cursor.execute(
                "INSERT INTO track_order (order_id, status, estimated_time) "
                "VALUES (%s, 'Pending', '00:30:00')",
                (order_id,)
            )
            connection.commit()
            print(f"[DEBUG] Inserted Order ID {order_id} into track_order")

        return {"success": True, "order_id": order_id}

    except mysql.connector.Error as err:
        print(f"[ERROR] Database error: {err}")
        return {"error": f"Database error: {err}"}

    finally:
        cursor.close()
        connection.close()


def update_order(order_id, food_items):
    """Updates the order with new food items and calculates total price."""
    connection = get_db_connection()
    if isinstance(connection, dict) and "error" in connection:
        return connection

    try:
        cursor = connection.cursor()

        # ✅ Ensure order_id exists in track_order before adding food
        cursor.execute("SELECT order_id FROM track_order WHERE order_id = %s", (order_id,))
        result = cursor.fetchone()

        if not result:
            return {"error": f"Order ID {order_id} does not exist in track_order."}

        ordered_items = []  # Store ordered items

        for item_name, quantity in food_items.items():
            cursor.execute("SELECT item_name, price FROM food_items WHERE item_name = %s", (item_name,))
            item_data = cursor.fetchone()

            if not item_data:
                return {"error": f"Item '{item_name}' not found in menu."}

            item_name, price = item_data
            if price is None:
                return {"error": f"Price for '{item_name}' is missing in the database."}

            # ✅ Convert price to Decimal to avoid float multiplication issues
            total_price = Decimal(str(price)) * Decimal(str(quantity))

            cursor.execute(
                """INSERT INTO orders_food (order_id, item_name, quantity, total_price) 
                   VALUES (%s, %s, %s, %s) 
                   ON DUPLICATE KEY UPDATE 
                   quantity = quantity + %s, total_price = total_price + %s""",
                (order_id, item_name, quantity, total_price, quantity, total_price)
            )

            ordered_items.append(f"{quantity} {item_name}")  # Append ordered items

        connection.commit()  # ✅ Commit all changes after the loop

        ordered_items_str = ", ".join(ordered_items)
        return {
            "order_id": order_id,
            "message": f"Your order has been placed  ✅ ! Order ID: {order_id}. Items: {ordered_items_str}.Do you want anything else? (Remove/add/confirm order)?"
        }

    except mysql.connector.Error as err:  # ✅ Ensure correct exception syntax
        return {"error": f"Database error: {err}"}

    finally:
        if 'cursor' in locals():  # ✅ Ensure cursor exists before closing
            cursor.close()
        connection.close()


def add_to_existing_order(order_id: int, items: dict):
    """Adds new items to an existing order and returns a detailed success message."""
    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)

        for item, quantity in items.items():
            item = item.strip().lower()  # Ensure proper formatting
            # Fetch item price from food_items
            cursor.execute("SELECT price FROM food_items WHERE item_name = %s", (item,))
            item_data = cursor.fetchone()

            if not item_data:
                return {"error": f"Item '{item}' not found in menu."}


            price_per_item = float(item_data["price"])
            total_price = price_per_item * quantity
            tax_amount = total_price * 0.05  # Example: 5% tax
            discount_amount = total_price * 0.1  # Example: 10% discount
            final_price = total_price + tax_amount - discount_amount

            # ✅ Corrected quantity update in orders_food
            cursor.execute("""
                           INSERT INTO orders_food (order_id, item_name, quantity, total_price)
                           VALUES (%s, %s, %s, %s)
                           ON DUPLICATE KEY UPDATE 
                           quantity = orders_food.quantity + VALUES(quantity), 
                           total_price = orders_food.total_price + VALUES(total_price)
                       """, (order_id, item, quantity, total_price))

            # ✅ Ensure correct quantity update in `final_bill`
            cursor.execute("""
                            INSERT INTO final_bill (order_id, item_name, price_per_item, quantity, 
                                                   total_price, tax_amount, discount_amount, final_price, bill_date)
                            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, NOW())
                            ON DUPLICATE KEY UPDATE 
                            quantity = final_bill.quantity + VALUES(quantity), 
                            total_price = final_bill.total_price + VALUES(total_price),
                            tax_amount = final_bill.tax_amount + VALUES(tax_amount),
                            discount_amount = final_bill.discount_amount + VALUES(discount_amount),
                            final_price = final_bill.final_price + VALUES(final_price)
                        """, (
            order_id, item, price_per_item, quantity, total_price, tax_amount, discount_amount, final_price))

        conn.commit()
        return {"message": f"✅ Successfully added {', '.join(items.keys())} to order {order_id}🎉."
                           f"Do you want anything else? (Remove/add/confirm order)?"}

    except Exception as e:
        print("❌ Error adding to order:", e)
        return {"error": f"Failed to add items to order {order_id}: {str(e)}"}
    finally:
        cursor.close()
        conn.close()

def remove_from_existing_order(order_id: int, items: list, quantities: list):
    """Removes specific quantities of items from an existing order and returns a detailed message."""
    try:
        conn = get_db_connection()
        with conn.cursor() as cursor:
            for item, quantity in zip(items, quantities):
                # Reduce quantity by the given amount
                cursor.execute("""
                    UPDATE orders_food 
                    SET quantity = GREATEST(quantity - %s, 0) 
                    WHERE order_id = %s AND item_name = %s
                """, (quantity, order_id, item))

                # Remove item if quantity reaches 0
                cursor.execute("""
                    DELETE FROM orders_food 
                    WHERE order_id = %s AND item_name = %s AND quantity = 0
                """, (order_id, item))

        conn.commit()

        # Generate detailed response message
        item_list = [f"{quantity} {item}" for item, quantity in zip(items, quantities)]
        items_text = " and ".join(item_list)

        return {"message": f"✅ Successfully removed {items_text} from order {order_id}."}

    except Exception as e:
        print("❌ Error removing from order:", e)
        return {"error": f"Failed to remove items from order {order_id}: {str(e)}"}

    finally:
        conn.close()



def confirm_order(order_id: int):
    """Confirms an order by updating its status."""
    try:
        conn = get_db_connection()
        with conn.cursor() as cursor:
            cursor.execute("""
                UPDATE track_order 
                SET status = 'Confirmed' 
                WHERE order_id = %s
            """, (order_id,))

        conn.commit()
        return {"message": f"Order {order_id} has been confirmed successfully ✅.Do you want to checkout? Say Show_bill."}

    except Exception as e:
        print("❌ Error confirming order:", e)
        return {"error": f"Failed to confirm order {order_id}: {str(e)}"}

    finally:
        conn.close()




def get_final_bill(order_id):
    """Fetches the final bill for a given order ID."""
    connection = get_db_connection()
    if isinstance(connection, dict) and "error" in connection:
        return connection  # Return error if DB connection fails

    try:
        cursor = connection.cursor(dictionary=True)

        query = """
        SELECT item_name, price_per_item, quantity, total_price, tax_amount, discount_amount, final_price
        FROM final_bill WHERE order_id = %s
        """
        cursor.execute(query, (order_id,))
        bill_items = cursor.fetchall()

        if not bill_items:
            return {"error": f"No bill found for Order ID {order_id}."}

        return bill_items  # ✅ Return bill details as a list of dictionaries

    except mysql.connector.Error as err:
        return {"error": f"Database error: {err}"}

    finally:
        cursor.close()
        connection.close()

def generate_qr_code(payment_url, filename):
    """Generates a QR code for the given payment URL and saves it as an image."""
    qr_path = os.path.join(QR_CODE_DIR, filename)
    if not os.path.exists(qr_path):  # Avoid regenerating existing QR codes
        qr = qrcode.make(payment_url)
        qr.save(qr_path)
        print(f"[DEBUG] QR Code generated: {qr_path}")
    return qr_path

def update_payment_status(order_id, payment_status, transaction_id):
    """Updates the payment status in the database."""
    connection = get_db_connection()
    if isinstance(connection, dict) and "error" in connection:
        return connection

    try:
        cursor = connection.cursor()

        # Update payment status in final_bill table
        cursor.execute("""
            UPDATE final_bill 
            SET payment_status = %s, transaction_id = %s
            WHERE order_id = %s
        """, (payment_status, transaction_id, order_id))

        connection.commit()
        return {"message": f"Payment status updated for Order ID {order_id}."}

    except mysql.connector.Error as err:
        return {"error": f"Database error: {err}"}

    finally:
        cursor.close()
        connection.close()

def get_payment_status(order_id: int) -> dict:
    """Fetches the payment status and QR codes for a given order."""
    connection = get_db_connection()
    if isinstance(connection, dict) and "error" in connection:
        return connection

    try:
        with connection.cursor(dictionary=True) as cursor:
            cursor.execute("""
                SELECT payment_status, transaction_id FROM final_bill WHERE order_id = %s
            """, (order_id,))
            result = cursor.fetchone()

            if result:
                googlepay_qr = os.path.join(QR_CODE_DIR, "googlepay_qr.png")
                phonepe_qr = os.path.join(QR_CODE_DIR, "phonepe_qr.png")

                result["googlepay_qr"] = googlepay_qr if os.path.exists(googlepay_qr) else None
                result["phonepe_qr"] = phonepe_qr if os.path.exists(phonepe_qr) else None

                return result
            else:
                return {"error": f"No payment record found for Order ID {order_id}."}

    except mysql.connector.Error as err:
        return {"error": f"Database error: {err}"}

    finally:
        connection.close()
