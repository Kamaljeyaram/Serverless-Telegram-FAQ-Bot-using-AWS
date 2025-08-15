
import boto3

# Connect to DynamoDB
dynamodb = boto3.resource('dynamodb', region_name='ap-south-1')
table = dynamodb.Table('FAQTable')

faq_items = [
    {"question": "where is my order?", "answer": "Please provide your order ID."},
    {"question": "return policy", "answer": "You can return items within 30 days."},
    {"question": "12345", "answer": "Your order is out for delivery."},
    {"question": "shipping time", "answer": "Orders are shipped within 2-3 business days."},
    {"question": "payment methods", "answer": "We accept credit cards, debit cards, UPI, and PayPal."},
    {"question": "store hours", "answer": "We are open from 9 AM to 9 PM, Monday to Saturday."},
    {"question": "contact support", "answer": "You can contact our support team at support@example.com or call 1800-123-456."},
    {"question": "cancel order", "answer": "You can cancel your order within 24 hours of placing it."},
    {"question": "track order", "answer": "Please provide your order ID to track your order."},
    {"question": "discount codes", "answer": "Check our offers page for the latest discount codes."},
    {"question": "gift cards", "answer": "We offer gift cards in denominations of ₹500, ₹1000, and ₹2000."},
    {"question": "international shipping", "answer": "Yes, we ship to most countries worldwide. Shipping costs vary."},
    {"question": "order confirmation", "answer": "You will receive an order confirmation email within a few minutes of purchase."},
    {"question": "warranty policy", "answer": "Most products come with a 1-year manufacturer warranty."},
    {"question": "exchange policy", "answer": "You can exchange items within 15 days of delivery."},
    {"question": "how to reset password", "answer": "Click on 'Forgot Password' at login to reset your password."},
    {"question": "loyalty program", "answer": "Join our loyalty program to earn points on every purchase."},
    {"question": "order delay", "answer": "Some delays may occur due to high demand or weather conditions."},
    {"question": "bulk orders", "answer": "For bulk orders, contact sales@example.com for special pricing."},
    {"question": "refund process", "answer": "Refunds are processed within 5-7 business days after approval."},
    {"question": "how to change address", "answer": "You can update your address in your account before the order ships."},
    {"question": "product availability", "answer": "If an item is out of stock, you can sign up for restock notifications."},
    {"question": "safe payment", "answer": "All transactions are secured with 256-bit SSL encryption."},
    {"question": "order packaging", "answer": "We use eco-friendly packaging for all orders."}
]

# Insert into DynamoDB
with table.batch_writer() as batch:
    for item in faq_items:
        batch.put_item(Item=item)

print("FAQs added successfully!")
