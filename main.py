


from flask import Flask, render_template, request, jsonify
from payment import calculate_payment

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    error = None
    if request.method == "POST":
        try:
            # Fixed: changed square brackets [] to parentheses ()
            amount = float(request.form.get("amount", ""))
            result = calculate_payment(amount)
        except (ValueError, TypeError):
            error = "Invalid amount"
    return render_template("index.html", result=result, error=error)


@app.route("/api/payment", methods=["POST"])  # Restricted to POST since it expects JSON
def payment_api():
    try:
        data = request.get_json(silent=True)
        if not data:
            raise ValueError("Invalid request")
        amount = float(data.get("amount", ""))
        result = calculate_payment(amount)
        return jsonify({"result": result})
    except (ValueError, TypeError):
        return jsonify({"error": "Invalid payment request"}), 400


@app.route("/api/health")
def health():
    return jsonify({"status": "ok"}), 200


if __name__ == "__main__":
    app.run(debug=True)



