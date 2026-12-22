# F. Small leads carried from chunk 1

1. **The `www.google.com:443` requests during the proofs.** In the proof run on master (`../kill-fix/`), the server's
   PDF Chromium starts with `--proxy-server=127.0.0.1:9` and `--proxy-bypass-list=<-loopback>` (a dead proxy: it cannot
   reach the internet), while the test client's browser starts with `--disable-background-networking` and
   `--disable-component-update` but no proxy flag. The three refused `www.google.com` connections came during that
   run, so most likely from the test client's browser (inferred from the flags, not traced to a connection). Test
   client only; the demo's PDF browser has the dead proxy. A `--proxy-server` like the server's would close it.
2. **Does the demo image have a `kill` program?** Not checked: there is no Docker daemon here, and Debian 13's chromium
   package dependencies were not looked up. On master it no longer matters (kill(2)); on the live demo (rc2 plus
   patches, before the fix) it decides between the kill-all (procps present, a Chromium group id starting with 1) and a
   left-running Chromium group after each PDF (no procps). Worth one `docker exec moqui-mr-demo ls /usr/bin/kill` on the
   demo host.
