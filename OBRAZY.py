from fastapi import FastAPI
import cv2
import numpy as np
from urllib.request import Request, urlopen
import threading
import uuid
import queue
app = FastAPI()
tasks = {}
task_queue = queue.Queue()

def detect_people(image):
    hog = cv2.HOGDescriptor()
    hog.setSVMDetector(cv2.HOGDescriptor_getDefaultPeopleDetector())
    boxes, _ = hog.detectMultiScale(image)
    return len(boxes)

def worker():
    while True:
        task_id, image = task_queue.get()
        process_task(task_id, image)
        task_queue.task_done()

def process_task(task_id, image):
    tasks[task_id]["status"] = "processing"
    try:
        count = detect_people(image)
        tasks[task_id]["result"] = count
        tasks[task_id]["status"] = "done"
    except Exception as e:
        tasks[task_id]["status"] = "error"
        tasks[task_id]["result"] = str(e)

for _ in range(4):
    t = threading.Thread(target=worker, daemon=True)
    t.start()

@app.get("/detect/local")
def detect_local():
    task_id = str(uuid.uuid4())
    tasks[task_id] = {"status": "queued", "result": None}
    image = cv2.imread("projekt.jpg")
    task_queue.put((task_id, image))
    return {"task_id": task_id}

@app.get("/detect/url")
def detect_url(url: str):
    task_id = str(uuid.uuid4())
    tasks[task_id] = {"status": "queued", "result": None}
    req = Request(url, headers={"User-Agent": "Mozilla/5.0"})
    image = np.asarray(bytearray(urlopen(req).read()), dtype="uint8")
    image = cv2.imdecode(image, cv2.IMREAD_COLOR)
    task_queue.put((task_id, image))
    return {"task_id": task_id}

@app.get("/status/{task_id}")
def status(task_id: str):
    return tasks.get(task_id, {"error": "Nie ma takiego zadania"})