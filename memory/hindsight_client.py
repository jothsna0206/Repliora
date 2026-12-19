
from hindsight_client import Hindsight


def get_hindsight_client():
    """Create a fresh Hindsight client when needed."""
    return Hindsight(
        base_url="http://localhost:8888",
        api_key=None
    )
