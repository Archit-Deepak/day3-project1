from flask import Flask, request, Response
import plivo

app = Flask(__name__)


@app.route("/api/health", methods=["GET"])
def health():
    return {"status": "ok"}


@app.route("/api/webhook-test", methods=["POST"])
def webhook_test():
    print("Incoming webhook data:", request.form.to_dict())

    response = plivo.plivoxml.ResponseElement()
    response.add(plivo.plivoxml.SpeakElement("Hello, this is a test"))

    return Response(response.to_string(), mimetype="text/xml")


if __name__ == "__main__":
    app.run(debug=True, port=5000)
