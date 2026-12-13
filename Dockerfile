FROM python:3.12-alpine3.23

WORKDIR /app

COPY . . 

RUN pip install --no-cache-dir -r req.txt

EXPOSE 8000

CMD python code.py