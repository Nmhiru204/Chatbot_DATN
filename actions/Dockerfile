# Base image của rasa-sdk
FROM rasa/rasa-sdk:3.6.2

# 👉 Chuyển sang user root để có quyền cài lib
USER root

WORKDIR /app

# Copy thư mục actions vào container
COPY ./actions /app/actions

# Cài thêm requests (lúc này đang là root nên có quyền ghi vào /opt/venv)
RUN /opt/venv/bin/pip install --no-cache-dir requests

# (Tuỳ bạn) Có thể chuyển lại về user mặc định không root,
# nhưng để dev thì cứ để root cũng được:
# USER 1001

# Start action server
CMD ["start", "--actions", "actions.actions", "--debug"]
