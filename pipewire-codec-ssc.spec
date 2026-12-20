%global toolchain clang
%global upstream_name SamsungScalableCodec-linux

Name:           pipewire-codec-ssc
Version:        0.1.0
Release:        1%{?dist}
Summary:        Samsung Scalable Codec plugin for PipeWire

License:        GPL-3.0-or-later AND BSD-3-Clause AND MIT
URL:            https://github.com/lori28167/SamsungScalableCodec-linux
Source0:        %{url}/archive/refs/heads/main.tar.gz#/%{upstream_name}-%{version}.tar.gz

BuildRequires:  clang
BuildRequires:  meson
BuildRequires:  ninja-build
BuildRequires:  pkgconf-pkg-config
BuildRequires:  pkgconfig(libspa-0.2)
BuildRequires:  pkgconfig(libpipewire-0.3)
BuildRequires:  pipewire-devel
BuildRequires:  bluez-libs-devel

Requires:       pipewire%{?_isa}
Requires:       pipewire-libs%{?_isa}
Requires:       pipewire-plugin-bluez%{?_isa}
Requires:       wireplumber

%description
An independent implementation of Samsung Scalable Codec (SSC)
for Bluetooth audio streaming to compatible Samsung Galaxy Buds.

Provides a PipeWire A2DP codec plugin supporting standard SSC
and experimental SSC UHQ modes.

The plugin occupies the unused aptX codec slot in Fedora's
PipeWire Bluetooth implementation.

%prep
%autosetup -n %{upstream_name}-main

# Make SPA support mandatory.
sed -i "s/dependency('libspa-0.2', required: false)/dependency('libspa-0.2', required: true)/" meson.build

%build
export CC=clang
export CXX=clang++
export JOBS=%{_smp_build_ncpus}

%meson
%meson_build

%install
%meson_install

# Ensure the Bluetooth codec plugin was built and installed.
test -f %{buildroot}%{_libdir}/spa-0.2/bluez5/libspa-codec-bluez5-aptx.so

%check
%meson_test

%files
%license LICENSE
%doc README.md
%{_libdir}/spa-0.2/bluez5/libspa-codec-bluez5-aptx.so

%changelog
* Sun Dec 20 2026 Rafał Rosner - 0.1.0-1
- Initial RPM package
