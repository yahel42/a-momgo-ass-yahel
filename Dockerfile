FROM python:3.10

RUN apt-app update

COPY . /postgres_python

WORKDIR /postgres_python

RUN pip install -r requirements.txt

ENTERYPOINT["python", "postgres.py"]