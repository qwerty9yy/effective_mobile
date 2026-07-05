import uvicorn

PORT = 8080
HOST = "0.0.0.0"

if __name__ == '__main__':
    uvicorn.run("app:app", host=HOST, port=PORT)