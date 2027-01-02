# Чтение файлов по SFTP из Node.js

Необязательная функция для доверенного кода Node.js 24. Выберите адрес,
путь к файлу на сервере, имя пользователя и локальный ключ на стороне
хоста. Заранее получите отпечаток ключа сервера по доверенному каналу.
Не передавайте выбор этих параметров гостевой программе WASI.

```js
import {read} from './abi/full/sftp/index.mjs';

const bytes = await read({
  host: process.env.SFTP_IP,
  port: 22,
  username: process.env.SFTP_USER,
  identity: process.env.SFTP_IDENTITY,
  fingerprint: process.env.SFTP_FINGERPRINT,
  path: '/data/sample.bin',
  maxBytes: 1048576
});
```

Укажите IP-адрес, отпечаток OpenSSH в формате `SHA256:…` и абсолютные пути.
Локальный файл с ключом без пароля должен быть доступен только владельцу.
На Windows ограничьте доступ средствами ОС. По умолчанию предел составляет
1 МиБ, максимальный предел — 16 МиБ. При превышении функция возвращает
ошибку. Команды, пересылка портов и запись на сервер не предусмотрены.

# Reading a file over SFTP from Node.js

Use this optional API from trusted Node.js 24 code. The host chooses every
parameter, including the IP address, absolute remote path and local identity.
Obtain the OpenSSH `SHA256:…` fingerprint independently and pin it in advance.
Use an absolute path to an unencrypted, owner-only private key. Apply a private
ACL on Windows. The promise resolves to a Buffer. The default limit is 1 MiB,
the maximum is 16 MiB, and a longer file causes rejection. The API offers
no shell, port forwarding or uploads.

The packaged ssh2 client runs without native add-ons. Its Ed25519 capability
test uses an ephemeral key pair. No credentials are bundled. Run
`node abi/full/sftp/check.mjs` for offline input checks. An optional
integration test requires a non-root POSIX user, `ssh-keygen` and
`/usr/sbin/sshd`. Run `LMX_WASI_TEST_SSH=1 node abi/full/sftp/check.mjs`.
It generates temporary keys, starts an isolated read-only SFTP service on
loopback, checks file contents, size limits and host key pinning, then removes
the temporary files. These test tools are unnecessary at runtime.
