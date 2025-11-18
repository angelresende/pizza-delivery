# Usa a imagem oficial do Python 3.10 mais leve (slim) como base
FROM python:3.10-slim

# Define o diretório de trabalho dentro do contêiner
WORKDIR /app

# Copia o arquivo de dependências e instala as bibliotecas.
COPY requirements.txt .
RUN pip install --upgrade pip
RUN pip install -r requirements.txt

# Copia o restante do código da aplicação (incluindo a pasta 'app' e .env)
COPY . .

# Expõe a porta que o Uvicorn usará
EXPOSE 8000

# Comando para rodar a aplicação com Uvicorn.
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]