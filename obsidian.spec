
%global debug_package %{nil}
%global _build_id_links none
%global __strip /bin/true
%global __brp_strip /bin/true
%global __brp_strip_comment_note /bin/true
%global __brp_strip_static_archive /bin/true

Name:           obsidian
Version:        1.16.2
Release:        1%{?dist}
Summary:        Personal knowledge base and Markdown editor
License:        LicenseRef-Proprietary
URL:            https://obsidian.md/

Source0:        https://github.com/obsidianmd/obsidian-releases/releases/download/v%{version}/obsidian-%{version}.tar.gz
Source1:        https://github.com/obsidianmd/obsidian-releases/releases/download/v%{version}/obsidian-%{version}-arm64.tar.gz

ExclusiveArch:  x86_64 aarch64

BuildRequires:  desktop-file-utils

Requires:       gtk3
Requires:       nss
Requires:       nspr
Requires:       alsa-lib
Requires:       libdrm
Requires:       mesa-libgbm
Requires:       libxkbcommon

%description
Obsidian is a personal knowledge base and Markdown editor
with support for interconnected notes, plugins and canvas.

%prep
%ifarch aarch64
%setup -q -T -b 1 -n obsidian-%{version}-arm64
%else
%setup -q -n obsidian-%{version}
%endif

%build
# Precompiled upstream binaries.

%install
install -d %{buildroot}%{_libdir}/%{name}
cp -a . %{buildroot}%{_libdir}/%{name}/

install -d %{buildroot}%{_bindir}

ln -s ../%{_lib}/%{name}/obsidian \
    %{buildroot}%{_bindir}/obsidian

ln -s ../%{_lib}/%{name}/obsidian-cli \
    %{buildroot}%{_bindir}/obsidian-cli

install -Dm0644 resources/icon.png \
    %{buildroot}%{_datadir}/icons/hicolor/512x512/apps/obsidian.png

install -d %{buildroot}%{_datadir}/applications

cat > %{buildroot}%{_datadir}/applications/obsidian.desktop <<'EOF'
[Desktop Entry]
Name=Obsidian
Comment=Personal knowledge base and Markdown editor
Exec=obsidian %U
Icon=obsidian
Terminal=false
Type=Application
Categories=Office;Utility;
MimeType=x-scheme-handler/obsidian;
StartupWMClass=obsidian
StartupNotify=true
EOF

desktop-file-validate \
    %{buildroot}%{_datadir}/applications/obsidian.desktop

%files
%license LICENSE.electron.txt LICENSES.chromium.html
%{_libdir}/%{name}/
%{_bindir}/obsidian
%{_bindir}/obsidian-cli
%{_datadir}/applications/obsidian.desktop
%{_datadir}/icons/hicolor/512x512/apps/obsidian.png

%changelog
* Sun Dec 27 2026 Rafał - 1.16.2-1
- Initial RPM package
- Support x86_64 and aarch64
