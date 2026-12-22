# Host and route checks on the demo-server conf from the client namespace (an address that is not Cloudflare's)
for h in demo.moqui.org demo-shop.moqui.org demo-community.moqui.org evil.example 10.200.0.1:8443 DEMO.MOQUI.ORG demo.moqui.org.evil.example; do
  for p in / /Login /apps /apps/system /account /forum /members /rest/s1/mantle/my/tasks /rest/s1/moqui/terminal /termws /notws /qapps /assist /sso /Device /js/MoquiLib.js; do
    printf '%s %s %s\n' "$(curl -sk --noproxy '*' -o /tmp/hb -w '%{http_code}' --resolve "$h:8443:10.200.0.1" -H "Host: $h" "https://10.200.0.1:8443$p")" "$h" "$p"
  done
done
