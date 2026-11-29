# Script that fetches booking capacity data
# API: FastAPI that receives dates as input, returns capacity data to be used by the fair-RM-model
# Also has endpoint for Gantt chart
# Two functionalities: get random realisation, e.g. random booking Gantt from a semi-random simulation, and
#                      get test/ experiment pre-defined samples

from fastapi import FastAPI

app = FastAPI()

@app.get("/health")
async def root():
    return {"message": "Hello World"}

@app.get("/get-capacity-by-dates")
async def get_capacity_by_dates(date_from, date_to):
    x = date_from
    print(x, "helloo")
    return x

@app.get("/get-booking-gantt-by-dates")
async def get_gantt_by_dates(date_from, date_to):
    y = date_from
    return y

if __name__ == "__main__":
    get_capacity_by_dates("blabla", "bleble")
    print("hhf")

# test git account