from flask import Flask, render_template, request, redirect, url_for
import os
from PIL import Image, ImageEnhance
import random

app = Flask(__name__)

# ✅ Folders
UPLOAD_FOLDER = "uploads"
OUTPUT_FOLDER = "static/output"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

# 🔥 SIMULATED GAN: Enhance Image
def generate_clear_image(image_path, epoch=1):
    img = Image.open(image_path)
    factor = 1 + (int(epoch) * 0.3)  # Epoch simulation

    img = ImageEnhance.Sharpness(img).enhance(2 * factor)
    img = ImageEnhance.Contrast(img).enhance(1.5 * factor)
    img = ImageEnhance.Brightness(img).enhance(1.2 * factor)

    return img

# 🏠 HOME PAGE
@app.route('/')
def home():
    return render_template("index.html")

# 📤 UPLOAD + GENERATE IMAGE
@app.route('/upload', methods=['GET', 'POST'])
def upload():
    if request.method == 'POST':
        file = request.files['image']
        epoch = request.form.get('epoch', 1)

        if file:
            # Save uploaded image
            filepath = os.path.join(UPLOAD_FOLDER, file.filename)
            file.save(filepath)

            # Generate enhanced image
            img = generate_clear_image(filepath, epoch)
            clear_name = "clear_" + file.filename
            clear_path = os.path.join(OUTPUT_FOLDER, clear_name)
            img.save(clear_path)

            return redirect(url_for('result', img=clear_name))

    return render_template("upload.html")

# 🖼 RESULT PAGE
@app.route('/result')
def result():
    img = request.args.get('img')
    return render_template(
        "result.html",
        output_image=url_for('static', filename='output/' + img),
        img_name=img
    )

# 🧪 DISCRIMINATOR PAGE
@app.route('/discriminator')
def discriminator():
    # Randomly decide real or fake (simulation)
    result = random.choice(["REAL IMAGE", "FAKE IMAGE"])
    return render_template("discriminator.html", result=result)

# ▶ RUN SERVER
if __name__ == "__main__":
    app.run(debug=True)