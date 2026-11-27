# podman run --privileged --rm -ti fedora:42 /bin/bash
set -xe

O=masatake-agent
B=kvm-snapshot
N=42

dnf -y install diffutils git autoconf automake gcc make gawk
dnf -y builddep strace
if ! [ -e fedora${N}-strace-kvm ]; then
    git clone --branch="$B"  --single-branch http://github.com/$O/strace fedora${N}-strace-kvm
fi
(
    cd fedora${N}-strace-kvm
    bash ./bootstrap
    ./configure
    make -j
    test -x ./src/strace
    cp src/strace ../strace-fedora${N}
)
