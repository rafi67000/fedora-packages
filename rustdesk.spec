Name:           rustdesk
Version:        1.5.5
Release:        3%{?dist}
Summary:        Open-source remote desktop software
License:        AGPL-3.0-only
URL:            https://github.com/rustdesk/rustdesk

Source0:        %{url}/releases/download/%{version}/rustdesk-%{version}-0.x86_64.rpm
Source1:        %{url}/releases/download/%{version}/rustdesk-%{version}-0.aarch64.rpm

ExclusiveArch:  x86_64 aarch64

BuildRequires:  rpm
BuildRequires:  cpio
BuildRequires:  systemd-rpm-macros

Requires:       gtk3
Requires:       libxcb
Requires:       libXfixes
Requires:       alsa-lib
Requires:       libva
Requires:       gstreamer1-plugins-base

Recommends:     libayatana-appindicator-gtk3
Recommends:     libxdo
Recommends:     libdrm
Recommends:     mesa-libEGL
Recommends:     mesa-libGLES

%global debug_package %{nil}
%global __os_install_post %{nil}

%global __provides_exclude_from ^/usr/(share|lib)/rustdesk/.*$
%global __requires_exclude ^lib(desktop_drop_plugin|desktop_multi_window_plugin|file_selector_linux_plugin|flutter_custom_cursor_plugin|flutter_linux_gtk|screen_retriever_plugin|tray_manager_plugin|url_launcher_linux_plugin|window_manager_plugin|window_size_plugin|texture_rgba_renderer_plugin|librustdesk)[.]so.*$
%global __requires_exclude_from ^/usr/lib/rustdesk/.*$

%global _build_id_links none

%description
RustDesk is an open-source remote desktop application
written in Rust.

This package redistributes the official upstream binaries
with RPM-managed desktop integration and systemd service.

%prep
%setup -q -c -T

%ifarch x86_64
rpm2cpio %{SOURCE0} | cpio -idm --quiet
%endif

%ifarch aarch64
rpm2cpio %{SOURCE1} | cpio -idm --quiet
%endif

%build
# Official precompiled binaries.

%install
mkdir -p %{buildroot}/usr
cp -a usr/. %{buildroot}/usr/

install -Dm644 \
    usr/share/rustdesk/files/rustdesk.service \
    %{buildroot}%{_unitdir}/rustdesk.service

install -Dm644 \
    usr/share/rustdesk/files/rustdesk.desktop \
    %{buildroot}%{_datadir}/applications/rustdesk.desktop

install -Dm644 \
    usr/share/rustdesk/files/rustdesk-link.desktop \
    %{buildroot}%{_datadir}/applications/rustdesk-link.desktop

mkdir -p %{buildroot}%{_bindir}

ln -sf ../share/rustdesk/rustdesk \
    %{buildroot}%{_bindir}/rustdesk

rm -rf %{buildroot}/usr/lib/.build-id

%post
%systemd_post rustdesk.service

%preun
%systemd_preun rustdesk.service

%postun
%systemd_postun_with_restart rustdesk.service

%files
%{_bindir}/rustdesk
%{_datadir}/rustdesk/
%{_datadir}/applications/rustdesk.desktop
%{_datadir}/applications/rustdesk-link.desktop
%{_datadir}/icons/hicolor/256x256/apps/rustdesk.png
%{_datadir}/icons/hicolor/scalable/apps/rustdesk.svg
%{_unitdir}/rustdesk.service
%dir /usr/lib/rustdesk
/usr/lib/rustdesk/*

%changelog
* Fri Dec 25 2026 Package Maintainer - 1.5.5-1
- Repackage official upstream binaries
- Support x86_64 and aarch64
- Use RPM-managed systemd and desktop integration
