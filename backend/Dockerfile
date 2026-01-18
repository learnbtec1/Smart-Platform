FROM python:3.14-slim

WORKDIR /app
# build context is the `backend/` folder, copy its contents into the image
COPY . /app

RUN pip install --upgrade pip \
    && pip install -r requirements.txt

ENV PYTHONUNBUFFERED=1
EXPOSE 10000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "10000"]
