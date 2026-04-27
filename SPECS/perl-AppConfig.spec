Name:           perl-AppConfig
Version:        1.71
Release:        1%{?dist}
Summary:        Perl module for reading configuration files
Summary(ru):    Чтение конфигурационных файлов для Perl
License:        GPL-1.0-or-later OR Artistic-1.0-Perl
URL:            https://metacpan.org/release/AppConfig
Source0:        https://cpan.metacpan.org/authors/id/N/NE/NEILB/AppConfig-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

# RU: Фильтруем ложный unversioned provide AppConfig::State из Getopt.pm.
# EN: Filter a bogus unversioned AppConfig::State provide coming from Getopt.pm.
%global         __provides_exclude %{?__provides_exclude:%__provides_exclude|}^perl\\(AppConfig::State\\)$

BuildRequires:  make
BuildRequires:  perl
BuildRequires:  perl(ExtUtils::MakeMaker)

BuildRequires:  perl(Getopt::Long) >= 2.17

%{?perl_default_filter}

%description
AppConfig provides modules for parsing configuration files and command line arguments. It also includes an interface to Getopt::Long for more feature-rich command line parsing.

%description -l ru
AppConfig предоставляет модули для разбора конфигурационных файлов и аргументов командной строки. Также включён интерфейс к Getopt::Long для более функционального разбора параметров.

%prep
%autosetup -n AppConfig-%{version}

%build
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1
%make_build

%install
%{__make} pure_install DESTDIR=%{buildroot}

find %{buildroot} -type f -name perllocal.pod -delete
%perl_process_packlist
find %{buildroot} -type f -name '*.bs' -size 0 -delete
%perl_gen_filelist

%{_fixperms} -c %{buildroot}

%files -f %{name}.files
%license LICENSE
%doc Changes README TODO

%changelog
* Tue Jan 20 2026 NiceOS Team <niceos@ncsgp.ru> - 1.71-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
