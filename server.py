from flask import Flask, jsonify
from dotenv import load_dotenv
from flasgger import Swagger
import subprocess
import os

load_dotenv()

app = Flask(__name__)

Swagger(app, template={
    "info": {
        "title": "Pi API Server",
        "description": "HTTP trigger interface for launching background scripts",
        "version": "1.0.0"
    }
})

@app.route("/ynab/run", methods=["POST"])
def run_ynab():
    """
    Run the YNAB receipt processing script
    ---
    responses:
      200:
        description: Script output
        schema:
          type: object
          properties:
            output:
              type: string
              description: stdout from the script
            errors:
              type: string
              description: stderr from the script
    """
    result = subprocess.run(
        [os.getenv("PYTHON_PATH"), os.getenv("YNAB_SCRIPT_PATH")],
        capture_output=True, text=True
    )
    return jsonify({"output": result.stdout, "errors": result.stderr})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)