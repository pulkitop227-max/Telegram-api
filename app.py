import os
import requests
from flask import Flask, request, jsonify

# 🔗 ORIGINAL API (jo already working hai)
UPSTREAM_URL = "https://tele-to-num-by-dimpiii.vercel.app/api/tele"
UPSTREAM_KEY = os.environ.get("UPSTREAM_KEY", "dimpiii-modz")
TIMEOUT = 15

# 🔥 AAPKI BRANDING
BRANDING = {
    "👑 owner": "pulkitinfobot",
    "👨‍💻 developer": "@pulkitinfobot",
    "📢 channel": "@pulkit_osint",
    "🔌 api_hub": "@official_pulkit",
    "⚡ powered_by": "pulkit_official",
}

# Original API ki branding fields — inhe response se hata denge
STRIP_FIELDS = [
    "credit", "developer", "channel", "api_hub", "powered_by",
    "owner", "👑 owner", "👨‍💻 developer", "📢 channel",
    "🔌 api_hub", "⚡ powered_by",
]

app = Flask(__name__)


@app.route("/api/tele", methods=["GET"])
def tele():
    userid = (request.args.get("userid") or "").strip()

    if not userid or not userid.isdigit():
        return jsonify({
            **BRANDING,
            "status": False,
            "error": "Valid numeric userid required",
        }), 400

    try:
        r = requests.get(
            UPSTREAM_URL,
            params={"userid": userid, "key": UPSTREAM_KEY},
            timeout=TIMEOUT,
        )
        data = r.json()
        upstream_status = r.status_code
    except requests.exceptions.Timeout:
        return jsonify({**BRANDING, "status": False,
                        "error": "Upstream timeout"}), 504
    except requests.exceptions.RequestException as e:
        return jsonify({**BRANDING, "status": False,
                        "error": f"Upstream error: {str(e)}"}), 502
    except ValueError:
        return jsonify({**BRANDING, "status": False,
                        "error": "Invalid upstream response"}), 502

    # Unki branding strip karo
    for f in STRIP_FIELDS:
        data.pop(f, None)

    # Apni branding prepend karo
    merged = {**BRANDING, **data}
    return jsonify(merged), upstream_status


@app.route("/", methods=["GET"])
def root():
    return jsonify({
        **BRANDING,
        "status": True,
        "message": "API live. Use /api/tele?userid=XXX",
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)