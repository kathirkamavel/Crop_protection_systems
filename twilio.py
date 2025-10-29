import http.client
import base64
import urllib.parse

def send_twilio_message(account_sid, auth_token, to_number, message_body):
    host = "api.twilio.com"
    endpoint = f"/2010-04-01/Accounts/{account_sid}/Messages.json"

    # Prepare the POST data
    post_data = urllib.parse.urlencode({
        "To": to_number,
        "From": "+1 712 522 5252",  # Replace with your Twilio phone number
        "Body": message_body
    })

    # Encode credentials for Basic Authentication
    credentials = base64.b64encode(f"{account_sid}:{auth_token}".encode()).decode()

    # Set up the HTTPS connection
    conn = http.client.HTTPSConnection(host)
    headers = {
        "Authorization": f"Basic {credentials}",
        "Content-Type": "application/x-www-form-urlencoded"
    }

    # Send the POST request
    conn.request("POST", endpoint, body=post_data, headers=headers)

    # Get the response
    response = conn.getresponse()
    response_data = response.read().decode()

    # Close the connection
    conn.close()

    return response_data

# Example usage
if __name__ == "__main__":
    account_sid = "ACba7b433162614bae421767983025fa89"
    auth_token = "01f68f0fdd1471a07813de726cba961c"
    to_number = "+919360454833"
    message_body = "Hello from Twilio!"

    response = send_twilio_message(account_sid, auth_token, to_number, message_body)
    print(response)