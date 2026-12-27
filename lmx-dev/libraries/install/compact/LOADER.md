# LMX Loader

Run `./lmx-loader about` to print the complete MIT license, including the author, contact address and website.

The executable includes its startup graph, HTTPS transport, catalogue and verification key. Keep the notices when redistributing it.

Run `./lmx-loader check` to verify the embedded list offline.
Run `./lmx-loader install list` to see compatible modules.
Run `./lmx-loader install add NAME VERSION --from FOLDER` to preview a local install, then add `--yes` to install it. Use `--online --yes` for a network operation. Refresh the catalogue separately with `install list --online --yes`.

For a ready application use `./lmx-loader install run NAME VERSION`. Installation itself never runs it. Remove that version with `./lmx-loader install remove NAME VERSION --yes`.
Source packages need a translator or compiler. For HTTPS the loader needs trusted roots, supplied by the builder, the operating system or a PEM file named by SSL_CERT_FILE.
