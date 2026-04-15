%define		package	Filesystem
%define		php_min_version 8.2
Summary:	Symfony Filesystem Component
Name:		php-symfony-Filesystem
Version:	7.2.9
Release:	2
License:	MIT
Group:		Development/Languages/PHP
Source0:	https://github.com/symfony/filesystem/archive/v%{version}/filesystem-%{version}.tar.gz
# Source0-md5:	9e2ccb675ceb6f788d7882667f4acaee
URL:		https://symfony.com/doc/current/components/filesystem.html
BuildRequires:	phpab
BuildRequires:	rpmbuild(macros) >= 1.610
Requires:	php(core) >= %{php_min_version}
Requires:	php(ctype)
Requires:	php(mbstring)
Requires:	php(spl)
Requires:	php-dirs >= 1.6
Obsoletes:	php-symfony2-Filesystem < 2.9
BuildArch:	noarch
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
The Filesystem component provides basic utilities for the filesystem.

%prep
%setup -q -n filesystem-%{version}

%build
phpab -n -e '*/Tests/*' -o autoload.php .

%install
rm -rf $RPM_BUILD_ROOT
install -d $RPM_BUILD_ROOT%{php_data_dir}/Symfony/Component/%{package}
cp -a *.php */ $RPM_BUILD_ROOT%{php_data_dir}/Symfony/Component/%{package}

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc CHANGELOG.md LICENSE README.md
%dir %{php_data_dir}/Symfony/Component/Filesystem
%{php_data_dir}/Symfony/Component/Filesystem/*.php
%{php_data_dir}/Symfony/Component/Filesystem/Exception
