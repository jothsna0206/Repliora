from hindsight_client import Hindsight

# Connect to our locally running Hindsight server
client = Hindsight(
    base_url="http://localhost:8888",
    api_key=None
)

def get_hindsight_client():
    return client