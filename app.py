from flask import Flask, jsonify, request
from jobfeed.feed import load, search

app = Flask(__name__)


@app.route("/jobs", methods=["GET"])
def get_jobs():
    jobs = load()

    city = request.args.get("city")
    role = request.args.get("q")

    fresher_only = request.args.get(
        "fresher_only", "true"
    ).lower() != "false"

    results = search(
        jobs,
        city=city,
        role_contains=role,
        fresher_only=fresher_only
    )

    return jsonify(results)


if __name__ == "__main__":
    app.run(debug=True)