# CashPy
# Copyright 2018 Alexandre Martins (a.k.a Maral Afris). All rights reserved.
FROM python:latest

ENV DB_CONTAINER=DB
ENV APPLICATION_HOST=0.0.0.0
ENV APPLICATION_PORT=3000

RUN apt-get update -y && apt-get install -y \
python3 \
python3-pip \
python3-dev

RUN pip install --upgrade pip

COPY . /

RUN pip install -r requirements.txt

EXPOSE $APPLICATION_PORT

CMD ["python", "server.py"]
