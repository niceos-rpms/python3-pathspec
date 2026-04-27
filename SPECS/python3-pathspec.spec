Name:           python3-pathspec
Version:        0.12.1
Release:        1%{?dist}
Summary:        The pathspec library for matching file path patterns in Python
Summary(ru):    Библиотека pathspec для сопоставления шаблонов путей в Python

License:        MIT
URL:            https://pypi.org/project/pathspec
Source0:        https://files.pythonhosted.org/packages/source/p/pathspec/pathspec-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

BuildRequires:  python3-devel
BuildRequires:  python3-pip
BuildRequires:  python3-setuptools
BuildRequires:  python3-wheel

Requires:       python3

%description
pathspec is a Python library for matching file and directory paths against a
variety of pattern styles (including gitignore-like wildmatch patterns). It is
useful for tooling that needs to include or exclude files based on path rules.

%description -l ru
pathspec — библиотека Python для сопоставления путей к файлам и каталогам с
различными стилями шаблонов (включая шаблоны в стиле .gitignore). Полезна для
инструментов, которым нужно включать или исключать файлы по правилам путей.

%prep
%autosetup -n pathspec-%{version}

%build
%{pyproject_wheel}

%install
%{pyproject_install}
if [ -d "%{buildroot}%{python3_sitelib}" ]; then
  find "%{buildroot}%{python3_sitelib}" -type f -name '*.pyc' -delete || :
  find "%{buildroot}%{python3_sitelib}" -type d -name '__pycache__' -prune -exec rm -rf {} + || :
fi

%check
%{__python3} -m unittest discover

%files
%{python3_sitelib}/*

%changelog
* Fri Jan 09 2026 NiceOS Team <niceos@ncsgp.ru> - 0.12.1-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
