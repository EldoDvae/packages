%global debug_package %{nil}

Name:               dux-music
Version:            0.1.1
Release:            1%{?dist}
Summary:            Music player for local libraries, YouTube Music, and Subsonic/Jellyfin servers

License:            MIT AND Apache-2.0 AND BSD-3-Clause AND LGPL-2.1-only AND OFL-1.1 AND Unlicense
URL:                https://github.com/Conava/dux-music
# Release tarball ships the dux-qml-common submodule and vendored Go modules
Source0:            %{url}/releases/download/v%{version}/%{name}-%{version}.tar.gz

# go toolchain tarballs for f44
Source1: https://go.dev/dl/go1.27.5.linux-amd64.tar.gz
Source2: https://go.dev/dl/go1.27.5.linux-arm64.tar.gz

BuildRequires:      golang
BuildRequires:      make

Requires:           (dux-qt-runtime >= 0.4.3 or dux-qt-runtime-git >= 0.4.3)
Requires:           hicolor-icon-theme
Requires:           glibc

Recommends:         mpv
Recommends:         ffmpeg
Recommends:         yt-dlp
Recommends:         deno
Recommends:         pipewire
Recommends:         pipewire-libs
Recommends:         pipewire-pulseaudio
Recommends:         (gnome-keyring or oo7-daemon or kwallet)
Recommends:         wireplumber
Recommends:         cast-helper
Recommends:         qt6-qtimageformats
Recommends:         google-noto-sans-cjk-fonts
Recommends:         xdg-utils

Provides:           dmusic = %{version}-%{release}
Conflicts:          dux-player

%description
Dux Music is a music player for local libraries, YouTube Music, and Navidrome,
Subsonic, and Jellyfin servers, designed in the style of Dux Shell. It adopts
the shell's colors, corners, and motion when Dux Shell is running, and works
standalone on Hyprland, Niri, KDE Plasma, or GNOME.

%prep
%autosetup -n %{name}-%{version} -p1

%build
%ifarch x86_64
tar -C %{_builddir} -xzf %{SOURCE1}
%endif
%ifarch aarch64
tar -C %{_builddir} -xzf %{SOURCE2}
%endif
export PATH="%{_builddir}/go/bin:$PATH"
export GOTOOLCHAIN=local
export GOPATH="%{_builddir}/gopath"
export GOPROXY=off
# -buildvcs=false: the tarball has no .git checkout
export GOFLAGS="-buildmode=pie -trimpath -mod=vendor -modcacherw -buildvcs=false"

%make_build QTRUNTIME=0 \
    VERSION="%{version}" \
    BUILD_TIME="$(date -u '+%%Y-%%m-%%d_%%H:%%M:%%S')"

%install
%make_install QTRUNTIME=0 \
    PREFIX="%{_prefix}" \
    LICENSE_DIR="%{_licensedir}/%{name}"

# Shell completions
%{buildroot}%{_bindir}/dmusic completion bash | \
    install -Dm644 /dev/stdin %{buildroot}%{_datadir}/bash-completion/completions/dmusic
%{buildroot}%{_bindir}/dmusic completion zsh | \
    install -Dm644 /dev/stdin %{buildroot}%{_datadir}/zsh/site-functions/_dmusic
%{buildroot}%{_bindir}/dmusic completion fish | \
    install -Dm644 /dev/stdin %{buildroot}%{_datadir}/fish/vendor_completions.d/dmusic.fish

%files
%license %{_licensedir}/%{name}/LICENSE
%license %{_licensedir}/%{name}/THIRD_PARTY_LICENSES
%doc README.md
%{_bindir}/dmusic
%{_datadir}/applications/io.github.conava.DuxMusic.desktop
%{_datadir}/metainfo/io.github.conava.DuxMusic.metainfo.xml
%dir %{_datadir}/icons/hicolor
%dir %{_datadir}/icons/hicolor/scalable
%dir %{_datadir}/icons/hicolor/scalable/apps
%{_datadir}/icons/hicolor/scalable/apps/dev.duxlabs.music.svg
%dir %{_datadir}/bash-completion
%dir %{_datadir}/bash-completion/completions
%{_datadir}/bash-completion/completions/dmusic
%dir %{_datadir}/zsh
%dir %{_datadir}/zsh/site-functions
%{_datadir}/zsh/site-functions/_dmusic
%dir %{_datadir}/fish
%dir %{_datadir}/fish/vendor_completions.d
%{_datadir}/fish/vendor_completions.d/dmusic.fish

