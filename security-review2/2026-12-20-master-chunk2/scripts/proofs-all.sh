source ~/env.sh
export no_proxy="$no_proxy,demo.moqui.org,.moqui.org" NO_PROXY="$NO_PROXY,demo.moqui.org,.moqui.org"
cd ~/mr-moqui
./moq test-client framework --proofs --release --nobuild -- --server https://demo.moqui.org --insecure --param user=john.doe --param password=moqui --param siteUrl=https://demo-shop.moqui.org --out ~/logs/pr5-all
