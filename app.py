from flask import Flask, render_template, request
import pandas as pd

app = Flask(__name__)

df = pd.read_csv("daily_water_consumption.csv")

# 🔹 Home Page (ONLY form)
@app.route("/")
def home():
    return render_template("home.html")


# 🔹 Results Page (Filtering happens here)
@app.route("/results", methods=["GET"])
def results():
    city = request.args.get("city")
    date = request.args.get("date")
    activity = request.args.get("activity")

    filtered_df = df.copy()

    # Apply filters
    if city:
        filtered_df = filtered_df[filtered_df["City"].str.contains(city, case=False)]

    if date:
        filtered_df = filtered_df[filtered_df["Date"].astype(str).str.contains(date)]

    if activity:
        filtered_df = filtered_df[filtered_df["Activity_Level"] == activity]

    # No result case
    if filtered_df.empty:
        return render_template("results.html", tables=None)

    table = filtered_df.to_html(classes="table", index=False)

    return render_template("results.html", tables=table)


if __name__ == "__main__":
    app.run(debug=True)