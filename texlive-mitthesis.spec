%global tl_name mitthesis
%global tl_revision 79286

Name:		texlive-%{tl_name}
Epoch:		1
Version:	1.23
Release:	%{tl_revision}.1
Summary:	A LaTeX template for an MIT thesis
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/mitthesis
License:	mit
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/mitthesis.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/mitthesis.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This class provides a LaTeX template for an MIT thesis or dissertation
formatted according to the requirements of the Massachusetts Institute
of Technology Libraries (as posted in 2025):
https://libraries.mit.edu/distinctive-collections/thesis-specs/ This
template is appropriate for an MIT thesis or MIT dissertation of any
type. This template works with either pdfLaTeX or LuaLaTeX. The
bibliography may be prepared with biblatex/biber. The class requires TeX
Live 2022 or later distributions. This template replaces the older
version of mitthesis.cls, which was first composed in the 1980s.

