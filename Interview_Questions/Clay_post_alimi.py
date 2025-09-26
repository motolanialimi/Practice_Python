import requests

url = "https://api.clay.com/v3/sources/webhook/pull-in-data-from-a-webhook-d2ca968f-5408-44f6-b763-7fe23204cd93"
payload = {
    "name": "Motolani Alimi",
    "email": "mgbenro@gmail.com",
    "linkedinUrl": "https://www.linkedin.com/in/motolani-a-alimi-3166a993/"
}

response = requests.post(url, json= payload)

print("Response Status Code:", response.status_code)
print("Response Body:", response.text)

with open("post_request_response.txt", "w") as file:
    file.write(f"Request Payload:\n{payload}\n")
    file.write(f"Response:\n{response.status_code}\n{response.text}")