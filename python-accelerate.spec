Name:		python-accelerate
Version:	1.15.0
Release:	1
Summary:	Simple way to train and use PyTorch models with multi-GPU
License:	Apache-2.0
Group:		Development/Python
URL:		https://github.com/huggingface/accelerate
Source0:	https://files.pythonhosted.org/packages/source/a/accelerate/accelerate-%{version}.tar.gz
BuildArch:	noarch
BuildSystem:	python
BuildRequires:	python
BuildRequires:	pkgconfig(python3)
BuildRequires:	python%{pyver}dist(pip)
BuildRequires:	python%{pyver}dist(wheel)
BuildRequires:	python%{pyver}dist(setuptools)

%description
Accelerate is a library that enables the same PyTorch code to be run
across any distributed configuration (single GPU, multi-GPU, TPU) by
adding just four lines of code.

%files
%doc README.md
%license LICENSE
%{_bindir}/accelerate
%{_bindir}/accelerate-config
%{_bindir}/accelerate-estimate-memory
%{_bindir}/accelerate-launch
%{_bindir}/accelerate-merge-weights
%{py_sitedir}/accelerate
%{py_sitedir}/accelerate-*.*-info
