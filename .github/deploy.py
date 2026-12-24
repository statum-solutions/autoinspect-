#!/usr/bin/env python3
"""Įkelia pasikeitusius site/ failus į autoinspect.lt per FTPS. Serveryje nieko netrina.

MODE=check  – tik prisijungia ir parodo, kas būtų įkelta (serveris nekeičiamas).
MODE=deploy – įkelia. Jei aplanke jau yra kita svetainė, sustoja, nebent TAKEOVER=true.
"""
import ftplib
import hashlib
import io
import json
import os
import posixpath
import ssl
import subprocess
import sys

DOMAIN = "autoinspect.lt"
SITE = "site/"
STATE = ".deploy-state.json"
SKIP = {".gitkeep", ".DS_Store"}
LAST = (".html", ".php")  # puslapiai keliami po CSS/JS/paveikslėlių
# Ką hostingas sukuria pats – tai nėra svetainė
HOSTING_FILES = {".", "..", ".well-known", "cgi-bin", "default.php", ".ftpquota", STATE}


def log(msg=""):
    print(msg, flush=True)


def fail(msg):
    log(f"::error::{msg}")
    sys.exit(1)


def site_files():
    """{kelias serveryje: sha256} visiems git'e esantiems site/ failams."""
    out = subprocess.run(["git", "ls-files", "-z", "--", SITE], capture_output=True, check=True).stdout
    hashes = {}
    for path in out.decode().split("\0"):
        if path and posixpath.basename(path) not in SKIP:
            with open(path, "rb") as fh:
                hashes[path[len(SITE):]] = hashlib.sha256(fh.read()).hexdigest()
    return hashes


class FTPS(ftplib.FTP_TLS):
    """FTPS, kuris duomenų kanalui pakartotinai naudoja TLS sesiją (to reikalauja kai kurie serveriai)."""

    def ntransfercmd(self, cmd, rest=None):
        conn, size = ftplib.FTP.ntransfercmd(self, cmd, rest)
        if self._prot_p:
            conn = self.context.wrap_socket(conn, server_hostname=self.host, session=self.sock.session)
        return conn, size


def connect():
    # Jungiamasi per IP, todėl sertifikato vardas nesutampa ir netikrinamas (kaip NETSTATUM.LT)
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    ctx.maximum_version = ssl.TLSVersion.TLSv1_2
    f = FTPS(context=ctx, timeout=30)
    f.connect(os.environ["FTP_SERVER"].strip(), int(os.environ.get("FTP_PORT") or 21))
    f.login(os.environ["FTP_USERNAME"].strip(), os.environ["FTP_PASSWORD"])
    f.prot_p()
    f.set_pasv(True)
    f.voidcmd("TYPE I")
    return f


def find_root(f):
    """Svetainės aplankas. Neaiškiu atveju sustoja, kad nepataikytų į kitą svetainę."""
    home = f.pwd()

    def enter(path):
        try:
            f.cwd(posixpath.join(home, path))
            return f.pwd()
        except ftplib.error_perm:
            return None
        finally:
            f.cwd(home)

    explicit = (os.environ.get("FTP_DIR") or "").strip()
    if explicit:
        return enter(explicit) or fail(f"FTP_DIR aplankas nerastas: {explicit}")
    root = enter(f"domains/{DOMAIN}/public_html")
    if root:
        return root
    if enter("domains"):
        fail(f"Paskyroje yra domains/, bet nėra domains/{DOMAIN}/public_html – nieko neįkelta.")
    return enter("public_html") or home


def read_state(f, root):
    buf = io.BytesIO()
    try:
        f.retrbinary(f"RETR {posixpath.join(root, STATE)}", buf.write)
    except ftplib.error_perm:
        return None
    return json.loads(buf.getvalue() or b"{}")


def foreign_files(f, root):
    """Aplanke jau esantys failai, kurių neįkėlė šis skriptas."""
    f.cwd(root)
    try:
        names = {posixpath.basename(n) for n in f.nlst()}
    except ftplib.error_perm as e:
        if not str(e).startswith("550"):
            raise
        names = set()  # kai kurie serveriai taip atsako į tuščią aplanką
    for hidden in (".htaccess", "index.html", "index.php"):  # NLST paslėptų failų gali nerodyti
        try:
            f.size(hidden)
            names.add(hidden)
        except ftplib.error_perm:
            pass
    return sorted(names - HOSTING_FILES)


def main():
    deploy = os.environ.get("MODE") == "deploy"
    takeover = os.environ.get("TAKEOVER") == "true"
    files = site_files()
    log(f"Failų {SITE} aplanke: {len(files)}")
    if deploy and not files:
        log(f"::notice::{SITE} tuščias – nėra ko kelti.")
        return

    for key in ("FTP_SERVER", "FTP_USERNAME", "FTP_PASSWORD"):
        if not os.environ.get(key):
            fail(f"Nėra {key} (Settings → Secrets and variables → Actions).")

    f = connect()
    log("Prisijungta (FTPS).")
    root = find_root(f)
    log(f"Svetainės aplankas: {root}")

    state = read_state(f, root)
    if state is None:
        found = foreign_files(f, root)
        log(f"Pirmas įkėlimas. Svetimų failų aplanke: {len(found)}")
        for name in found[:50]:
            log(f"  {name}")
        if found and deploy and not takeover:
            fail("Aplanke jau yra failų – nieko neįkelta. Jei juos galima perrašyti, "
                 "paleiskite rankiniu būdu su „takeover“.")
        state = {}

    changed = [p for p, h in files.items() if state.get(p) != h]
    changed.sort(key=lambda p: (p.endswith(LAST), p in state, p))
    for p in sorted(set(state) - set(files)):
        log(f"::warning::{p} repozitorijoje nebėra, bet serveryje paliktas.")

    if not deploy:
        log(f"Patikra: būtų įkelta failų: {len(changed)}. Serveris nepakeistas.")
        for p in changed:
            log(f"  {p}")
        f.quit()
        return

    log(f"Keliama failų: {len(changed)}")
    made = set()

    def ensure_dir(rel_dir):
        cur = ""
        for part in filter(None, rel_dir.split("/")):
            cur = posixpath.join(cur, part)
            if cur not in made:
                try:
                    f.mkd(posixpath.join(root, cur))
                except ftplib.error_perm:
                    pass  # jau yra
                made.add(cur)

    def save_state():
        data = json.dumps(state, indent=0, sort_keys=True).encode()
        f.storbinary(f"STOR {posixpath.join(root, STATE)}", io.BytesIO(data))

    for p in changed:
        for attempt in (1, 2):
            try:
                ensure_dir(posixpath.dirname(p))
                with open(SITE + p, "rb") as fh:
                    f.storbinary(f"STOR {posixpath.join(root, p)}", fh)
                break
            except ftplib.all_errors as e:
                f.close()
                f = connect()
                if attempt == 2:
                    save_state()  # kas jau įkelta, kitą kartą nebekeliama
                    fail(f"Nepavyko įkelti {p}: {e}")
                log(f"  pakartojama {p} ({e})")
        state[p] = files[p]
        log(f"  ✓ {p}")

    if changed:
        save_state()
    f.quit()
    log(f"Baigta. Įkelta failų: {len(changed)}. Nieko neištrinta.")

    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary, "a") as s:
            s.write(f"### Įkelta failų: {len(changed)}\n\n" + "".join(f"- `{p}`\n" for p in changed))


if __name__ == "__main__":
    main()
