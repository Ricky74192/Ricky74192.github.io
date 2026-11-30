import subprocess, pathlib
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
out_dir = pathlib.Path.home() / "AppData/Local/hermes/cache/scratch"
pages = [("ap_home", "https://ricky74192.github.io/", 1400, 1400),
         ("ap_pubs", "https://ricky74192.github.io/publications/", 1400, 1100),
         ("ap_cv",   "https://ricky74192.github.io/cv/", 1400, 1100)]
for name, url, w, h in pages:
    out = out_dir / f"{name}.png"
    cmd = [EDGE, "--headless=new", "--disable-gpu", "--hide-scrollbars",
           "--force-device-scale-factor=1", "--blink-settings=preferredColorScheme=1",
           "--virtual-time-budget=6000",
           f"--user-data-dir={out_dir/'eprof_ap'}", f"--window-size={w},{h}",
           f"--screenshot={out}", url]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
    print(name, r.returncode, out.stat().st_size if out.exists() else 0)
