import urequests
import ujson

class APIClient:
    def __init__(self, url):
        self.url = url

    def send(self, payload):
        try:
            headers = {"Content-Type": "application/json"}
            response = urequests.post(
                self.url,
                data=ujson.dumps(payload),
                headers=headers
            )
            response.close()
        except Exception as e:
            print("HTTP Error:", e)