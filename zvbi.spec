%define libname %mklibname %{name} 0
%define develname %mklibname %{name} -d

Name:		zvbi
Version:	0.2.47
Release:	1
Summary:	Raw VBI, Teletext and Closed Caption decoding library
License:	GPL-2.0-or-later AND LGPL-2.1-or-later
Group:		Video
Url:		https://github.com/zapping-vbi/zvbi
Source0:	https://github.com/zapping-vbi/zvbi/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz
BuildRequires:	autoconf
BuildRequires:	automake
BuildRequires:	libtool-base
BuildRequires:	slibtool
BuildRequires:	make
BuildRequires:	pkgconfig(x11)
BuildRequires:	pkgconfig(libpng)
BuildRequires:	gettext-devel
Requires:	gettext >= 0.10.36

%description
Non versionated files of zvbi, mainly libzvbi0 translations

%package -n %{libname}
Summary:	Raw VBI, Teletext and Closed Caption decoding library
Group:		Video

%description -n %{libname}
VBI stands for Vertical Blanking Interval, a gap between the image
data transmitted in an analog video signal. This gap is used to
transmit AM modulated data for various data services like Teletext and
Closed Caption.

The zvbi library provides routines to:
* read from raw VBI sampling devices (both V4L and V4L2 API are supported),
* a versatile raw vbi bit slicer,
* decoders for various data services and basic search,
* demodulate raw to sliced VBI data,
* interpret the data of several popular services.
* render and export functions for text pages.

The library is the vbi decoding backbone of the Zapping Gnome TV viewer
and Zapzilla Teletext browser.

%package -n %{develname}
Summary:	Header files for developing apps which will use libzvbi
Group:		Development/C
Requires:	%{libname} = %{EVRD}
Provides:	lib%{name}-devel = %{EVRD}
Provides:	%{name}-devel

%description -n %{develname}
Header files and static library of bzip2 functions, for developing apps which
will use the zvbi library (aka libzvbi)

%prep
%autosetup -p1

%build
autoreconf -fi
%configure \
	--disable-static \
	--disable-tests \
	--disable-examples \
	--without-doxygen

%install
%make_install
%find_lang %{name}
find %{buildroot} -name '*.a' -delete
find %{buildroot} -name '*.la' -delete

%files -f %{name}.lang
%defattr(644,root,root,755)
%doc COPYING.md
# sbindir and bindir are both /usr/bin. Listing both globs fails with
# "File listed twice".
%attr(755,root,root) %{_bindir}/*
%{_mandir}/man1/*


%files -n %{libname}
%doc AUTHORS COPYING.md NEWS README.md
%{_libdir}/libzvbi*.so.*

%files -n %{develname}
%defattr(644,root,root,755)
%doc BUGS ChangeLog TODO COPYING.md README.md
%{_libdir}/lib*.so
%{_libdir}/pkgconfig/*
%{_includedir}/libzvbi.h
