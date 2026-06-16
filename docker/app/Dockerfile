FROM python:alpine
ENV PYTHONUNBUFFERED 1

RUN mkdir -p /code
WORKDIR /code
COPY . .

RUN python -m pip install --upgrade pip
RUN python -m pip install -r requirements.txt
