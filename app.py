"""
Project Title : Contact Management System
Assignment    : 6
Student Name  : Anshuman Malik
Roll Number   : 2401010086
Date          : 09 April 2026
"""

from flask import Flask, redirect, render_template, request, url_for

app = Flask(__name__)

# Using a simple in-memory list as required in the assignment.
# This keeps the project easy to understand without adding a database.
contacts = [
    {
        "id": 1,
        "name": "Rahul Verma",
        "phone": "9876543210",
        "email": "rahul@example.com",
    },
    {
        "id": 2,
        "name": "Priya Sharma",
        "phone": "9123456780",
        "email": "priya@example.com",
    },
]

next_contact_id = 3


def find_contact(contact_id):
    """Return a contact dictionary that matches the given id."""
    for contact in contacts:
        if contact["id"] == contact_id:
            return contact
    return None


@app.route("/")
def home():
    """Display all contacts and support simple search by name or phone."""
    search_query = request.args.get("search", "").strip().lower()

    if search_query:
        filtered_contacts = [
            contact
            for contact in contacts
            if search_query in contact["name"].lower()
            or search_query in contact["phone"].lower()
        ]
    else:
        filtered_contacts = contacts

    return render_template(
        "index.html",
        contacts=filtered_contacts,
        search_query=request.args.get("search", "").strip(),
    )


@app.route("/add", methods=["GET", "POST"])
def add_contact():
    """Add a new contact after checking that fields are not empty."""
    global next_contact_id
    error_message = ""

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        phone = request.form.get("phone", "").strip()
        email = request.form.get("email", "").strip()

        if not name or not phone or not email:
            error_message = "All fields are required. Please fill every field."
        else:
            contacts.append(
                {
                    "id": next_contact_id,
                    "name": name,
                    "phone": phone,
                    "email": email,
                }
            )
            next_contact_id += 1
            return redirect(url_for("home"))

    return render_template("add_contact.html", error_message=error_message)


@app.route("/edit/<int:contact_id>", methods=["GET", "POST"])
def edit_contact(contact_id):
    """Edit an existing contact and keep the form pre-filled."""
    contact = find_contact(contact_id)
    error_message = ""

    if contact is None:
        return redirect(url_for("home"))

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        phone = request.form.get("phone", "").strip()
        email = request.form.get("email", "").strip()

        if not name or not phone or not email:
            error_message = "All fields are required. Please fill every field."
        else:
            contact["name"] = name
            contact["phone"] = phone
            contact["email"] = email
            return redirect(url_for("home"))

    return render_template(
        "edit_contact.html",
        contact=contact,
        error_message=error_message,
    )


@app.route("/delete/<int:contact_id>", methods=["POST"])
def delete_contact(contact_id):
    """Delete a contact and return to the home page."""
    contact = find_contact(contact_id)

    if contact is not None:
        contacts.remove(contact)

    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=True)
