"""Print local certificate public-key SHA-256 pin for the browser test."""
import sys,base64,hashlib
from pathlib import Path
from cryptography import x509
from cryptography.hazmat.primitives.serialization import Encoding,PublicFormat
cert=x509.load_pem_x509_certificate(Path(sys.argv[1]).read_bytes())
data=cert.public_key().public_bytes(Encoding.DER,PublicFormat.SubjectPublicKeyInfo)
print(base64.b64encode(hashlib.sha256(data).digest()).decode())
