# podman run --privileged --rm -ti docker.io/library/ubuntu:noble /bin/bash

O=masatake-agent
B=kvm-snapshot

apt update
apt -y install autoconf automake make gcc git libdw-dev diffutils gawk
if ! [ -e ubuntu-noble-strace-kvm ]; then
    git clone --branch="$B"  --single-branch http://github.com/"$O"/strace ubuntu-noble-strace-kvm
fi
(
    cd ubuntu-noble-strace-kvm
    bash ./bootstrap
    ./configure --disable-mpers
    make -j
    test -x ./src/strace
    cp src/strace ../strace-ubuntu-noble
)
