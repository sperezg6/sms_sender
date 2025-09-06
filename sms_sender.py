# Download the helper library from https://www.twilio.com/docs/python/install
import os
from twilio.rest import Client
from dotenv import load_dotenv

load_dotenv()

account_sid = os.getenv("ACCOUNT_SID")
auth_token = os.getenv("AUTH_TOKEN")
client = Client(account_sid, auth_token)

# message = client.messages.create(
#     messaging_service_sid=os.getenv("MG_SID"),
#     body="Test message from Twilio ENV",
#     from_=os.getenv("FROM_PHONE"),
#     to="+525519717767",
# )

message = client.messages.create(
    messaging_service_sid=os.getenv("MG_SID"),
    body=f"""Hello Santiago,
    
        This is a test message from Twilio using environment variables!
        Have a great day!

        Best regards,
        Your Twilio Bot
    """,
    from_=os.getenv("FROM_PHONE"),
    to="+525519717767",
)
print(message)