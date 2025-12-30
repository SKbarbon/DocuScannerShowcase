from flask import Flask, request, jsonify
import tempfile, os



def api_handle (server_class, flask_app: Flask):

    @flask_app.route("/api/booth/status")
    def api_status():
        return {"busy": server_class.data["busy"], "reason": "Someone is in control of the showcase!"}


    @flask_app.route("/api/scan", methods=["POST"])
    def scan_document():
        # 1. Validate input
        if "file" not in request.files:
            return jsonify({"error": "No file provided"}), 400

        uploaded_file = request.files["file"]

        if uploaded_file.filename == "":
            return jsonify({"error": "Empty filename"}), 400

        # 2. Create a temp file (NOT auto-deleted yet)
        temp_file = tempfile.NamedTemporaryFile(
            suffix=os.path.splitext(uploaded_file.filename)[1] or ".jpg",
            delete=False
        )

        try:
            # 3. Save uploaded image into temp file
            uploaded_file.save(temp_file.name)
            temp_file.close()

            # 4. Print temp path (for dev / logs / controller)
            print(f"[SCAN] Image stored temporarily at: {temp_file.name}")
            server_class.app_class.process_image(temp_file.name)

            # ------------------------------------------------
            # 🔮 PLACEHOLDER: your OCR / Vision pipeline here
            # result = process_image(temp_file.name)
            # ------------------------------------------------

            # Example dummy result
            result = {
                "status": "ok",
                "message": "Image received and processed"
            }

            return jsonify(result), 200

        finally:
            pass