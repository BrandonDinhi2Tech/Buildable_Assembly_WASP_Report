import os
from pathlib import Path
import json

import requests
from dotenv import load_dotenv

load_dotenv(Path(__file__).with_name(".env"))

base_url = os.environ["TRAVELER_BASE_URL"].rstrip("/")
api_key = os.environ["TRAVELER_API_KEY"]

# get list of tasks
def get_supply_task_list():
    response = requests.get(
        f"{base_url}/api/management/assignments/",
        headers={"Authorization": f"ApiKey {api_key}"},
        timeout=30,
    )
    response.raise_for_status()
    all_tasks = response.json()

    with open("all_tasks.json", "w", encoding="utf-8") as json_file:
        json.dump(all_tasks, json_file, indent=2, ensure_ascii=False)

    supply_tasks = [] # contains all uncompleted supply tasks
    # TODO: Brock needs to implement fields for quantity and WASP# so that I can use it to see if items are overdue
    for task in all_tasks:
        if task.get("task_type") == "supply" and task.get("is_completed") == False: # per Brock, is_completed is for the task's completion, completed is for the node's completion
            supply_tasks.append(
                (
                    task.get("id"),
                    task.get("title"),
                    task.get("task_type"),
                    task.get("work_order_number"),
                    task.get("po_number"),
                    task.get("start_date"),
                    task.get("end_date"),
                    task.get("is_completed"),
                    task.get("completion_date")
                )
            )
            print(task.get("id"))

if __name__ == "__main__":
    get_supply_task_list()
