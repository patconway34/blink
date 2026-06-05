from flask import Flask, render_template, request, jsonify
import os
import re
from datetime import datetime

app = Flask(__name__)

DEV_ROOT = "C:/dev"


@app.route("/")
def index():
    # Get list of project folders for the dropdown
    folders = sorted(
        [f for f in os.listdir(DEV_ROOT)
         if os.path.isdir(os.path.join(DEV_ROOT, f))
         and not f.startswith(".")
         and not f.endswith(".git")],
        key=str.lower,
    )
    return render_template("index.html", folders=folders)


@app.route("/upload", methods=["POST"])
def upload():
    if "file" not in request.files:
        return jsonify({"error": "No file"}), 400

    file = request.files["file"]
    name = request.form.get("name", "").strip()
    folder = request.form.get("folder", "").strip()

    if not name:
        name = datetime.now().strftime("%Y%m%d_%H%M%S")

    # Sanitize filename
    name = re.sub(r'[^\w\s\-.]', '', name).strip()
    name = re.sub(r'\s+', '_', name)

    # Get extension from original file
    _, ext = os.path.splitext(file.filename)
    if not ext:
        ext = ".jpg"

    # Don't double-add extension
    if not name.lower().endswith(ext.lower()):
        name += ext

    # Build save path
    if folder:
        save_dir = os.path.join(DEV_ROOT, folder)
    else:
        save_dir = DEV_ROOT

    if not os.path.isdir(save_dir):
        return jsonify({"error": f"Folder not found: {folder}"}), 400

    save_path = os.path.join(save_dir, name)

    # Avoid overwriting
    if os.path.exists(save_path):
        base, ext = os.path.splitext(save_path)
        i = 1
        while os.path.exists(f"{base}_{i}{ext}"):
            i += 1
        save_path = f"{base}_{i}{ext}"

    file.save(save_path)
    final_name = os.path.basename(save_path)
    return jsonify({"ok": True, "saved": final_name, "folder": folder or "dev root"})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5026, debug=True)
