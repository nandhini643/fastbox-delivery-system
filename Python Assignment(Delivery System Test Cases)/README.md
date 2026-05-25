 # FastBox Delivery Simulation System

## Project Overview
This project simulates a package delivery system.

The system:
- Reads JSON input data
- Finds the nearest delivery agent
- Calculates travel distance
- Tracks delivered packages
- Generates a final delivery report

---

## Technologies Used
- Python
- JSON
- Math Module

---

## Folder Structure

fastbox-delivery-system/
│
├── data/
├── output/
├── src/
│   └── main.py
│
├── README.md

---

## Assumptions
- Nearest agent is selected using Euclidean distance
- If two agents have the same distance, the first matching agent is selected
- Distance values are rounded to 2 decimal places

---

## How to Run

```bash
python src/main.py