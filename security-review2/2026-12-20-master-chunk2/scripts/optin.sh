# Run one opt-in proof spec from the client namespace against the demo server, as user moq. Args: out-dir spec param
source ~/env.sh
export no_proxy="$no_proxy,10.200.0.1" NO_PROXY="$NO_PROXY,10.200.0.1"
cd ~/mr-moqui
./moq test-client framework --proofs --release --nobuild -- --server https://10.200.0.1:8443 --insecure --param user=john.doe --param password=moqui --spec "$2" --param "$3" --out "$1"
