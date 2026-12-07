from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# In-memory list of sighting reports (resets when the server restarts)
sightings = []


@app.route("/", methods=["GET", "POST"])
def report():
    """Form page: report an alien sighting."""
    error = None
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        location = request.form.get("location", "").strip()
        ship_type = request.form.get("ship_type", "")
        alien_count = request.form.get("alien_count", "")
        threat = request.form.get("threat", "")
        abducted = request.form.get("abducted") == "yes"
        description = request.form.get("description", "").strip()

        if not name or not location or not alien_count or not threat:
            error = "Name, location, number of aliens, and threat level are required."
        else:
            sightings.append(
                {
                    "name": name,
                    "location": location,
                    "ship_type": ship_type,
                    "alien_count": int(alien_count),
                    "threat": threat,
                    "abducted": abducted,
                    "description": description,
                }
            )
            return redirect(url_for("sightings_list"))
    return render_template("report.html", error=error)


@app.route("/sightings")
def sightings_list():
    """Data page: shows every submitted sighting."""
    return render_template("sightings.html", sightings=sightings)


if __name__ == "__main__":
    app.run(debug=True)
