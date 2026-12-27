%global debug_package %{nil}
%global appid me.timschneeberger.GalaxyBudsClient
%global project GalaxyBudsClient/GalaxyBudsClient.csproj

%ifarch aarch64
%global rid linux-arm64
%else
%global rid linux-x64
%endif

Name:           galaxybudsclient
Version:        6.0.0
Release:        1%{?dist}
Summary:        Unofficial manager for Samsung Galaxy Buds
# Upstream application license; bundled NuGet dependency licenses need review.
License:        GPL-3.0-only
URL:            https://github.com/timschneeb/GalaxyBudsClient
Source0:        %{url}/archive/refs/tags/%{version}.tar.gz#/GalaxyBudsClient-%{version}.tar.gz

ExclusiveArch:  aarch64 x86_64

BuildRequires:  dotnet-sdk-11.0
BuildRequires:  desktop-file-utils
BuildRequires:  python3

Requires:       dotnet-runtime-11.0
Requires:       bluez
Requires:       bluez-libs
Requires:       fontconfig
Requires:       freetype
Requires:       libX11
Requires:       libXcursor
Requires:       libXi
Requires:       libXrandr
Requires:       libxkbcommon
Requires:       libSM
Requires:       libICE
Requires:       libglvnd-glx

%description
An unofficial desktop application for configuring and controlling Samsung
Galaxy Buds, including battery reporting, noise control, touch settings,
diagnostics and device-specific features.

%prep
%autosetup -n GalaxyBudsClient-%{version}

%build
export DOTNET_CLI_TELEMETRY_OPTOUT=1
export DOTNET_NOLOGO=1
export DOTNET_CLI_HOME="$PWD/.dotnet"
export NUGET_PACKAGES="$PWD/.nuget/packages"

# COPR build requires network access to restore NuGet dependencies.
dotnet restore %{project} \
    -r %{rid} \
    --configfile GalaxyBudsClient/nuget.config \
    -p:SelfContained=false \
    -p:PublishSingleFile=false \
    -p:IncludeAllContentForSelfExtract=false

# Use Fedora's .NET runtime instead of shipping a second copy.
dotnet publish %{project} \
    -f net11.0 \
    -r %{rid} \
    -c Release \
    --no-restore \
    --self-contained false \
    -p:UseAppHost=true \
    -p:PublishSingleFile=false \
    -p:IncludeAllContentForSelfExtract=false \
    -o "$PWD/publish"

%install
install -d %{buildroot}%{_libdir}/%{name}
cp -a publish/. %{buildroot}%{_libdir}/%{name}/
chmod 0755 %{buildroot}%{_libdir}/%{name}/GalaxyBudsClient

# Preserve upstream executable name for desktop integration.
install -d %{buildroot}%{_bindir}
cat > %{buildroot}%{_bindir}/GalaxyBudsClient <<'LAUNCHER'
#!/bin/sh
exec "%{_libdir}/%{name}/GalaxyBudsClient" "$@"
LAUNCHER
chmod 0755 %{buildroot}%{_bindir}/GalaxyBudsClient
ln -s GalaxyBudsClient %{buildroot}%{_bindir}/%{name}

desktop-file-install --dir=%{buildroot}%{_datadir}/applications \
    meta/flatpak/%{appid}.desktop

# Install the original PNG into the matching hicolor size directory.
iconsize=$(python3 -c 'import struct; f=open("GalaxyBudsClient/Resources/icon.png","rb"); f.seek(16); w,h=struct.unpack(">II",f.read(8)); print(f"{w}x{h}")')
install -Dpm0644 GalaxyBudsClient/Resources/icon.png \
    "%{buildroot}%{_datadir}/icons/hicolor/$iconsize/apps/%{appid}.png"

install -Dpm0644 meta/flatpak/%{appid}.metainfo.xml \
    %{buildroot}%{_datadir}/metainfo/%{appid}.metainfo.xml

%check
desktop-file-validate %{buildroot}%{_datadir}/applications/%{appid}.desktop
test -x %{buildroot}%{_libdir}/%{name}/GalaxyBudsClient
test -f %{buildroot}%{_libdir}/%{name}/GalaxyBudsClient.runtimeconfig.json

%files
%license LICENSE
%doc README.md
%{_bindir}/GalaxyBudsClient
%{_bindir}/%{name}
%{_libdir}/%{name}/
%{_datadir}/applications/%{appid}.desktop
%{_datadir}/icons/hicolor/*/apps/%{appid}.png
%{_datadir}/metainfo/%{appid}.metainfo.xml

%changelog
* Sun Dec 27 2026 Galaxy Buds Client RPM Packager <packager@localhost> - 6.0.0-1
- Initial source build for Fedora on aarch64 and x86_64
