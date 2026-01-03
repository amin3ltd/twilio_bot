import os
from flask import Flask, request
from dateutil import parser, tz
from twilio.twiml.messaging_response import MessagingResponse

# Initialize Flask app
app = Flask(__name__)

# Timezone conversion: New York
to_zone = tz.gettz('America/New_York')

@app.route('/', methods=['POST'])
def receive_sms():
    # Get incoming message
    body = request.values.get('Body', None)

    # Optional: get timestamp and convert to New York time
    timestamp = request.values.get('Timestamp', None)
    if timestamp:
        utc_time = parser.parse(timestamp)
        ny_time = utc_time.astimezone(to_zone)
        time_str = ny_time.strftime("%Y-%m-%d %H:%M:%S %Z")
        reply_text = f"Message received at {time_str}: {body}"
    else:
        reply_text = body or "Hello world!"

    # Create Twilio response
    resp = MessagingResponse()
    resp.message(reply_text)
    return str(resp)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)
