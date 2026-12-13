FROM docker.m.daocloud.io/library/python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -i https://pypi.tuna.tsinghua.edu.cn/simple -r requirements.txt
COPY . .
RUN python train.py
EXPOSE 5000
CMD ["python", "app.py"]