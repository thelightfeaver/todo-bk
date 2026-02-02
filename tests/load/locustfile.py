import locust
from locust import HttpUser, TaskSet, task, between

class UserBehavior(TaskSet):
    wait_time = between(1, 3)
    url = "http://localhost:8000"

    @task(1)
    def index(self):
        self.client.get("/")

    @task(2)
    def get_todo(self):
        self.client.get("/todo")