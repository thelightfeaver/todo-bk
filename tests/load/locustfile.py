from locust import HttpUser, task, between


class TodoBehavior(HttpUser):
    wait_time = between(1, 3)
    host = "http://localhost:8000"

    @task(1)
    def index(self):
        self.client.get("/")

    @task(2)
    def get_todo(self):
        self.client.get("/todo")
