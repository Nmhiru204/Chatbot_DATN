FROM rasa/rasa:3.6.20
USER root
COPY . /app
WORKDIR /app
# Ensure the training step can write helper files (some base images switch to a non-root user)
RUN rasa train
# (optional) switch back to a non-root user if the base image expects it at runtime
USER 1001
