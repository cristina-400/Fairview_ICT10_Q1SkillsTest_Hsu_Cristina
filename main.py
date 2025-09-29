from pyscript import document, display

def Create_order(e):
    name = document.getElementById("name").value
    number = document.getElementById("number").value
    address = document.getElementById("address").value  # fixed typo

    # Calculate total
    total = 0
    if document.getElementById("pizza").checked:
        total += 250
    if document.getElementById("burger").checked:
        total += 89
    if document.getElementById("spaghetti").checked:
        total += 195
    if document.getElementById("pasta").checked:
        total += 200
    if document.getElementById("salad").checked:
        total += 250
    if document.getElementById("roasted_chicken").checked:
        total += 350

    # Create message
    message = f"""
Student Profile:
Name: {name}
Address: {address}
Number: {number}

Order Summary:
Total: ₱{total}

Notes:
Order for {name} Address: {address} Contact number: {number}.
This information was gathered through input fields and displayed using a multiline string in Python via PyScript.
"""

    display(message, target="profileOutput")

# Attach the event listener
document.getElementById("submit").addEventListener("click", Create_order)
