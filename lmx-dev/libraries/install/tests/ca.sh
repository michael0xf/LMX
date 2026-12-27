# Sourced in a private temporary folder. This certificate is never installed.
cat >test.conf <<'EOF'
[req]
prompt = no
distinguished_name = subject
x509_extensions = certificate
[subject]
CN = localhost
[certificate]
subjectAltName = IP:127.0.0.1
basicConstraints = critical, CA:TRUE
EOF
openssl req -x509 -newkey rsa:2048 -sha256 -days 1 -nodes -config test.conf \
    -keyout key.pem -out ca.pem 2>tls.log || { cat tls.log >&2; exit 1; }
