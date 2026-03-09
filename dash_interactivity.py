import requests


response=requests.get("https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/t4-Vy4iOU19i8y6E3Px_ww/spacex-dash-app.py")

with open("spacex-dash-app.py", "wb") as file:
    file.write(response.content)

print(response.status_code)
#print(response.text)

