
import os

from flask import Flask, render_template, jsonify
from azure.identity import DefaultAzureCredential
from azure.keyvault.secrets import SecretClient
from azure.keyvault.keys import KeyClient
from azure.keyvault.certificates import CertificateClient

app = Flask(__name__)

# Azure Key Vault configuration
KEY_VAULT_URL = os.getenv("KEY_VAULT_URL")

credential = DefaultAzureCredential()

secret_client = None
key_client = None
certificate_client = None

if KEY_VAULT_URL:
    secret_client = SecretClient(
        vault_url=KEY_VAULT_URL,
        credential=credential
    )

    key_client = KeyClient(
        vault_url=KEY_VAULT_URL,
        credential=credential
    )

    certificate_client = CertificateClient(
        vault_url=KEY_VAULT_URL,
        credential=credential
    )


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "application": "Azure Key Vault Demo"
    })


@app.route("/secrets")
def get_secrets():
    if not secret_client:
        return jsonify({"error": "Key Vault URL not configured"}), 500

    secret_names = [
        "database-username",
        "database-password",
        "external-api-key"
    ]

    results = {}

    try:
        for name in secret_names:
            secret = secret_client.get_secret(name)

            # Never expose actual secret values
            results[name] = {
                "status": "retrieved",
                "version": secret.properties.version
            }

        return jsonify(results)

    except Exception:
        app.logger.exception("Key Vault secret retrieval failed")
        return jsonify({
            "error": "Unable to retrieve secrets from Key Vault"
        }), 500


@app.route("/keys")
def get_keys():
    if not key_client:
        return jsonify({"error": "Key Vault URL not configured"}), 500

    try:
        keys = [
            {
                "name": key.name,
                "enabled": key.properties.enabled
            }
            for key in key_client.list_properties_of_keys()
        ]

        return jsonify({"keys": keys})

    except Exception:
        app.logger.exception("Key Vault key listing failed")
        return jsonify({"error": "Unable to retrieve keys"}), 500


@app.route("/certificates")
def get_certificates():
    if not certificate_client:
        return jsonify({"error": "Key Vault URL not configured"}), 500

    try:
        certificates = [
            {
                "name": cert.name,
                "enabled": cert.properties.enabled
            }
            for cert in certificate_client.list_properties_of_certificates()
        ]

        return jsonify({"certificates": certificates})

    except Exception:
        app.logger.exception("Key Vault certificate listing failed")
        return jsonify({"error": "Unable to retrieve certificates"}), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)

