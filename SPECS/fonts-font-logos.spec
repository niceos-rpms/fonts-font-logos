Name:           fonts-font-logos
Version:        1.0.1.3
Release:        1%{?dist}
Summary:        Icon font for Distributions and FOSS
Summary(ru):    Иконковый шрифт для дистрибутивов и FOSS
License:        GPL-3.0-or-later
URL:            https://git.niceos.ru/Proxmox/fonts-font-logos
Source0:        %{name}-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

Requires(post):   fontconfig
Requires(postun): fontconfig

%description
Font-logos is an icon font containing logos of popular Linux distributions and
other open source software. Brand icons are trademarks of their respective
owners and should be used only to represent the referenced company or product.

%description -l ru
Font-logos — иконковый шрифт, содержащий логотипы популярных Linux-дистрибутивов
и другого открытого ПО. Значки брендов являются товарными знаками их владельцев
и должны использоваться только для обозначения соответствующих компаний или
продуктов.

%prep
%autosetup -n fonts-font-logos

%build
# RU: Нечего собирать.
# EN: Nothing to build.

%install
install -d %{buildroot}%{_datadir}/%{name}/fonts
install -d %{buildroot}%{_datadir}/%{name}/css
install -d %{buildroot}%{_datadir}/%{name}/vectors

install -m 0644 src/font-logos/assets/* %{buildroot}%{_datadir}/%{name}/fonts/
install -m 0644 src/font-logos.css %{buildroot}%{_datadir}/%{name}/css/
install -m 0644 src/font-logos/vectors/* %{buildroot}%{_datadir}/%{name}/vectors/

# RU: Переносим .ttf в директорию по политике.
# EN: Move the .ttf into the policy directory.
install -d %{buildroot}%{_datadir}/fonts/font-logos
mv %{buildroot}%{_datadir}/%{name}/fonts/font-logos.ttf %{buildroot}%{_datadir}/fonts/font-logos/

# RU: Делаем ссылку для совместимости.
# EN: Create a compatibility symlink.
ln -s %{_datadir}/fonts/font-logos/font-logos.ttf %{buildroot}%{_datadir}/%{name}/fonts/font-logos.ttf

%post
/usr/bin/fc-cache -s >/dev/null 2>&1 || :

%postun
/usr/bin/fc-cache -s >/dev/null 2>&1 || :

%files
%doc debian/copyright
%{_datadir}/%{name}
%{_datadir}/fonts/font-logos

%changelog
* Tue Jan 20 2026 NiceOS Team <niceos@ncsgp.ru> - 1.0.1.3-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
