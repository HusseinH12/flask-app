# stage 1
FROM python:3.13 AS build
RUN apt update -y && pip install flask


# stage 2
FROM python:3.13-slim
WORKDIR /app
RUN apt update -y
COPY --from=build /usr/local/  /usr/local/
COPY app.py .
CMD ["python", "app.py"]
