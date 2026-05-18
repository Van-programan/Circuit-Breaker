from ..clients.api_client import ApiClient

class Client:
    def __init__(self, base_url, api_client: ApiClient):
        self.base_url = base_url
        self.api_client = api_client

    def get_data_request(self):
        request_url = f"{self.base_url}/api/data"
        self.api_client.do_request(request_url)
