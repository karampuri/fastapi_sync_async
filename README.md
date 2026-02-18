pip install -r requirements.txt

# Run command
uvicorn app.main:app --reload

# with other port
uvicorn app.main:app --reload --port 9000