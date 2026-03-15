# Projeto 4 - Deploy de API Para Geração de Texto a Partir de Imagens com LLM
# Módulo Cliente

# Import
import requests

# URL da API
url = "http://localhost:3000/api"

# Payload (texto de entrada para o LLM)
#payload = {'text': (None, 'What is the man doing in the image?')}
#payload = {'text': (None, 'Wich color is the t-shirt in the image?')}
#payload = {'text': (None, 'Wich color is the cup in the image?')}
payload = {'text': (None, 'Wich color is the pig in the image?')}
#payload = {'text': (None, 'Wich color is the cat in the image?')}
#payload = {'text': (None, 'what do you see?')}

# Imagem enviada para o modelo
#file = [('image', open('imagem1.png','rb'))]
#file = [('image', open('imagem2.png','rb'))]
#file = [('image', open('imagem3.jpg','rb'))]
#file = [('image', open('imagem4.jpg','rb'))]
file = [('image', open('imagem5.jpeg','rb'))]

# Cabeçalho
headers = {'accept': 'application/json'}

# Faz a requisição à API e armazena a resposta
resposta = requests.request("POST", 
                            url, 
                            headers = headers, 
                            data = payload, 
                            files = file)

print(resposta.text)
