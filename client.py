import http.client
import ssl


print("Starting program")
context = ssl.create_default_context(cafile="./certificate.pem")
host = "10.230.47.30:8080"
context.check_hostname = False

conn = http.client.HTTPSConnection(host, context=context)
conn.request("GET", "/")
response = conn.getresponse()
print(response.status, response.reason)
data = response.read()
print(data)

body = "/67"
conn.request("POST", "/", body = body)
response = conn.getresponse()
print(response.status, response.reason)
data = response.read()
print(data)
print("ending program")