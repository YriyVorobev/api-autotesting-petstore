import os

stages = {
    "dev": "https://petstore.swagger.io/v2",
    "release": "https://petstore.swagger.io/v2"
}

def get_stage():
    stage_key = os.getenv("STAGE", "release")
    return stages[stage_key]