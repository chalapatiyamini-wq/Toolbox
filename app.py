from flask import Flask, render_template_string, request, send_file import qrcode import io

app = Flask(name)

HTML = """

<!DOCTYPE html>

<html> <head> <title>QR Code Generator</title> <style> body { font-family: Arial, sans-serif; text-align: center; background: #f0f4f8; padding: 50px; }


    .container {
        background: white;
        padding: 30px;
        border-radius: 12px;
        width: 350px;
        margin: auto;
        box-shadow: 0 4px 12px rgba(0,0,0,0.15);
    }

    input {
        padding: 12px;
        width: 90%;
        margin: 15px 0;
        border: 1px solid #ccc;
        border-radius: 5px;
    }

    button {
        background: #007bff;
        color: white;
        padding: 12px 20px;
        border: none;
        border-radius: 5px;
        cursor: pointer;
    }

    button:hover {
        background: #0056b3;
    }
</style>
</head>

<body> <div class="container"> <h2>QR Code Generator</h2>


    <form method="POST">
        <input type="text" name="data"
               placeholder="Enter text or URL" required>

        <br>

        <button type="submit">Generate QR Code</button>
    </form>

    {% if generated %}
        <h3>Your QR Code</h3>
        <img src="/qr-image" width="200">
        <br><br>
        <a href="/download">Download QR Code</a>
    {% endif %}
</div>
</body> </html> """

qr_image = None

@app.route("/", methods=["GET", "POST"]) def home(): global qr_image


generated = False

if request.method == "POST":
    data = request.form.get("data", "").strip()

    if data:
        qr = qrcode.make(data)

        qr_image = io.BytesIO()
        qr.save(qr_image, format="PNG")
        qr_image.seek(0)

        generated = True

return render_template_string(HTML, generated=generated)
@app.route("/qr-image") def show_qr(): if qr_image is None: return "Generate a QR code first", 404


qr_image.seek(0)
return send_file(qr_image, mimetype="image/png")
@app.route("/download") def download(): if qr_image is None: return "Generate a QR code first", 404


qr_image.seek(0)

return send_file(
    qr_image,
    mimetype="image/png",
    as_attachment=True,
    download_name="qrcode.png"
)
if name == "main": app.run(debug=True, port=5001)