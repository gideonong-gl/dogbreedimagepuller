

import requests

attempt_breed = requests.get("https://dog.ceo/api/breeds/list/all")
print(attempt_breed)

data_breed = attempt_breed.json()

print(list(data_breed["message"].keys()))

dog_breed = input("what dog breeds: ")

attempt = requests.get(f"https://dog.ceo/api/breed/{dog_breed}/images/random")
data_picture_first =  attempt.json()

link = data_picture_first['message']

attempt2=requests.get(link)

data_picture_final = attempt2.content


from PIL import Image

picture = open("dog.jpg", "wb")

picture.write(data_picture_final)

img = Image.open("dog.jpg")

img.show()