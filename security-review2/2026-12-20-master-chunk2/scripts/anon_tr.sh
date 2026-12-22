B=https://10.200.0.1:8443; J=/tmp/anonjar; rm -f $J
tok=$(curl -sk --noproxy '*' -c $J -b $J $B/Login | grep -oE 'name="moquiSessionToken" value="[0-9a-f]+"' | head -1 | grep -oE '[0-9a-f]{20,}')
for p in /assist/turn /assist/exportConversation /apps/ScreenTree /apps/setPreference /richTextImage /chatAssistCard /status /email /Device/redeem /WebPush/store /ChatKeys/query /rest/s1/moqui/terminal /rest/s1/moqui/hosting/offer /rest/s1/moqui/components/deploy /rest/s1/moqui/terminal/x/run; do
  echo "$(curl -sk --noproxy '*' -c $J -b $J -o /tmp/ab -w '%{http_code}' -X POST --data-urlencode moquiSessionToken=$tok --data-urlencode message=hi $B$p) $p $(head -c 110 /tmp/ab | tr '\n' ' ')"
done
