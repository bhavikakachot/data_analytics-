import time
import logging


# Configure logging
logging.basicConfig(
    filename='oauth_flow.log',
    level=logging.INFO,
    format='%(message)s',
    filemode='w'
)


# Fake OAuth Token Endpoint
def token_endpoint(client_id, client_secret):

    if client_id == 'demo_app' and client_secret == 'demo_secret':

        token = {
            'access_token': 'tok_' + str(time.time()),
            'token_type': 'Bearer',
            'expires_in': 3
        }

        logging.info(f"Token requested: {token['access_token']}")

        return token

    else:
        raise PermissionError("Invalid client credentials")


# Store token information
access_token = None
token_expiry = 0


# Get profile with automatic token refresh
def get_profile():

    global access_token, token_expiry

    # Check token expiry
    if access_token is None or time.time() >= token_expiry:

        print("Requesting new access token...")

        token = token_endpoint('demo_app', 'demo_secret')

        access_token = token['access_token']

        token_expiry = time.time() + token['expires_in']

        print("New Token:", access_token)

    else:
        print("Using existing token:", access_token)

    return {
        'name': 'Bhavika',
        'course': 'Data Science',
        'access_token': access_token
    }


# First profile request
print("----- First Request -----")
profile1 = get_profile()
print("Profile:", profile1)


# Wait 4 seconds
print("\nWaiting 4 seconds...")
time.sleep(4)


# Second profile request
print("\n----- Second Request -----")
profile2 = get_profile()
print("Profile:", profile2)