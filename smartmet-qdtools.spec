%define BINNAME qdtools
%define RPMNAME smartmet-%{BINNAME}
Summary: Command line tools for handling querydata
Name: %{RPMNAME}
Version: 26.12.11
Release: 1%{?dist}.fmi
License: MIT
Group: Development/Tools
URL: https://github.com/fmidev/smartmet-qdtools
Source0: %{name}.tar.gz
BuildRoot: %{_tmppath}/%{name}-%{version}-%{release}-buildroot-%(%{__id_u} -n)

# https://fedoraproject.org/wiki/Changes/Broken_RPATH_will_fail_rpmbuild
%global __brp_check_rpaths %{nil}

%if 0%{?rhel} && 0%{rhel} < 9
%define smartmet_boost boost169
%else
%define smartmet_boost boost
%endif

%define smartmet_fmt_min 12.0.0
%define smartmet_fmt_max 13.0.0
%define smartmet_fmt fmt-libs >= %{smartmet_fmt_min}, fmt-libs < %{smartmet_fmt_max}
%define smartmet_fmt_devel fmt-devel >= %{smartmet_fmt_min}, fmt-devel < %{smartmet_fmt_max}

BuildRequires: %{smartmet_boost}-devel
BuildRequires: bzip2-devel
BuildRequires: eccodes >= 2.48.0
BuildRequires: eccodes-devel >= 2.48.0
BuildRequires: %{smartmet_fmt_devel}
BuildRequires: gcc-c++
BuildRequires: gdal312-devel
BuildRequires: h5pp-devel
BuildRequires: hdf5-devel >= 1.8.12
BuildRequires: jemalloc-devel
BuildRequires: libbufr >= 3.2
BuildRequires: libjpeg-devel
BuildRequires: libpng-devel
BuildRequires: dtl
BuildRequires: make
BuildRequires: mdsplib >= 21.3.1
BuildRequires: netcdf-cxx4-devel
BuildRequires: netcdf-devel >= 4.3.3.1
BuildRequires: rpm-build
BuildRequires: smartmet-library-calculator-devel >= 26.12.3
BuildRequires: smartmet-library-gis-devel >= 26.12.3
BuildRequires: smartmet-library-imagine-devel >= 26.12.3
BuildRequires: smartmet-library-macgyver-devel >= 26.12.3
BuildRequires: smartmet-library-newbase-devel >= 26.12.4-1
BuildRequires: smartmet-library-smarttools-devel >= 26.12.3
BuildRequires: smartmet-timezones >= 26.9.26
BuildRequires: zlib-devel
Requires: %{smartmet_boost}-filesystem
Requires: %{smartmet_boost}-iostreams
Requires: %{smartmet_boost}-program-options
Requires: %{smartmet_boost}-regex
Requires: %{smartmet_boost}-system
Requires: %{smartmet_boost}-thread
Requires: bzip2-libs
Requires: eccodes >= 2.48.0
Requires: %{smartmet_fmt}
Requires: gdal312-libs
Requires: glibc
Requires: hdf5 >= 1.8.12
Requires: jemalloc
Requires: libbufr >= 3.2
Requires: libgcc
Requires: libjpeg
Requires: libpng
Requires: libstdc++
Requires: netcdf >= 4.3.3.1
Requires: netcdf-cxx4
Requires: smartmet-library-calculator >= 26.12.3
Requires: smartmet-library-gis >= 26.12.3
Requires: smartmet-library-imagine >= 26.12.3
Requires: smartmet-library-macgyver >= 26.12.3
Requires: smartmet-library-newbase >= 26.12.4-1
Requires: smartmet-library-smarttools >= 26.12.3
Requires: smartmet-timezones >= 26.9.26
Requires: zlib
#TestRequires: smartmet-library-macgyver-devel >= 26.12.3
#TestRequires: gcc-c++
#TestRequires: smartmet-library-newbase-devel >= 26.12.4-1
#TestRequires: smartmet-qdtools-test-data >= 26.12.3
#TestRequires: libbufr

Provides: ashtoqd = %{version}
Provides: bufrtoqd = %{version}
Provides: combinepgms2qd = %{version}
Provides: combineHistory = %{version}
Provides: csv2qd = %{version}
Provides: flash2qd = %{version}
Provides: grib2tojpg = %{version}
Provides: gribtoqd = %{version}
Provides: grib2toqd = %{version}
Provides: h5toqd = %{version}
Provides: kriging2qd = %{version}
Provides: laps2qd = %{version}
Provides: metar2qd = %{version}
Provides: nctoqd = %{version}
Provides: nc2qd = %{version}
Provides: radartoqd = %{version}
Provides: pgm2qd = %{version}
Provides: qd2csv = %{version}
Provides: qdtogrib = %{version}
Provides: qdversionchange = %{version}
Provides: synop2qd = %{version}
Provides: temp2qd = %{version}
Provides: wrftoqd = %{version}
Provides: qdarea = %{version}
Provides: qdcheck = %{version}
Provides: qdcombine = %{version}
Provides: qdcrop = %{version}
Provides: qddiff = %{version}
Provides: qddifference = %{version}
Provides: qdextract = %{version}
Provides: qdfilter = %{version}
Provides: qdgridcalc = %{version}
Provides: qdinfo = %{version}
Provides: qdinterpolatearea = %{version}
Provides: qdinterpolatetime = %{version}
Provides: qdmissing = %{version}
Provides: qdpoint = %{version}
Provides: qdproject = %{version}
Provides: qdscript = %{version}
Provides: qdset = %{version}
Provides: qdsmoother = %{version}
Provides: qdsounding = %{version}
Provides: qdsoundingindex = %{version}
Provides: qdsplit = %{version}
Provides: qdstat = %{version}
Provides: qdview = %{version}
Obsoletes: smartmet-qdconversion < 17.1.10
Obsoletes: smartmet-qdconversion-debuginfo < 17.1.10
Obsoletes: smartmet-qdtools < 17.1.10
Obsoletes: smartmet-qdtools.debuginfo < 17.1.10
Obsoletes: smartmet-qdarea < 17.1.12
Obsoletes: smartmet-qdarea-debuginfo < 17.1.12

%description
Command line tools for handling querydata

%prep
%setup -q -n %{RPMNAME}

%build
make %{_smp_mflags}

%install
%makeinstall

%clean

%files
%defattr(0775,root,root,0775)
%{_bindir}/ashtoqd
%{_bindir}/bufrtoqd
%{_bindir}/combinepgms2qd
%{_bindir}/combineHistory
%{_bindir}/csv2qd
%{_bindir}/flash2qd
%{_bindir}/grib2tojpg
%{_bindir}/grib2toqd
%{_bindir}/gribtoqd
%{_bindir}/h5toqd
%{_bindir}/kriging2qd
%{_bindir}/laps2qd
%{_bindir}/metar2qd
%{_bindir}/nc2qd
%{_bindir}/nctoqd
%{_bindir}/pgm2qd
%{_bindir}/qd2csv
%{_bindir}/qdarea
%{_bindir}/qdcheck
%{_bindir}/qdcombine
%{_bindir}/qdcrop
%{_bindir}/qddiff
%{_bindir}/qddifference
%{_bindir}/qdextract
%{_bindir}/qdfilter
%{_bindir}/qdgridcalc
%{_bindir}/qdinfo
%{_bindir}/qdinterpolatearea
%{_bindir}/qdinterpolatetime
%{_bindir}/qdmissing
%{_bindir}/qdpoint
%{_bindir}/qdproject
%{_bindir}/qdscript
%{_bindir}/qdset
%{_bindir}/qdsmoother
%{_bindir}/qdsounding
%{_bindir}/qdsoundingindex
%{_bindir}/qdsplit
%{_bindir}/qdstat
%{_bindir}/qdtogrib
%{_bindir}/qdversionchange
%{_bindir}/qdview
%{_bindir}/radartoqd
%{_bindir}/synop2qd
%{_bindir}/temp2qd
%{_bindir}/wrftoqd
%defattr(0664,root,root,0775)
%{_datadir}/smartmet/dictionaries/*.conf
%{_datadir}/smartmet/formats/grib.conf
%{_datadir}/smartmet/formats/netcdf.conf
%{_datadir}/smartmet/formats/bufr.conf
%{_datadir}/smartmet/parameters.csv
%{_datadir}/smartmet/stations.csv
%{_mandir}/man1/*.1.gz

%changelog
* Fri Dec 11 2026 Mika Heiskanen <mika.heiskanen@fmi.fi> - 26.12.11-1.fmi
- Removed redundant destructor declarations

* Tue Dec  8 2026 Andris Pavēnis <andris.pavenis@fmi.fi> 26.12.8-1.fmi
- Repackage

* Fri Dec 4 2026 Mika Heiskanen <mika.heiskanen@fmi.fi> - 26.12.4-1.fmi
- qdinfo, qdsounding, qdpoint and qdmissing reset the local time zone of newbase after changing TZ
- Requires newbase 26.12.4-1, which resolves the local time zone only once

* Thu Dec 3 2026 Mika Heiskanen <mika.heiskanen@fmi.fi> - 26.12.3-3.fmi
- Rebuilt against newbase 26.12.3-4, whose NFmiDataModifierStandardDeviation sums in double precision

* Thu Dec 3 2026 Mika Heiskanen <mika.heiskanen@fmi.fi> - 26.12.3-2.fmi
- Rebuilt against newbase 26.12.3-2, whose NFmiCommentStripper (base of NFmiPreProcessor) has a new member

* Thu Dec 3 2026 Mika Heiskanen <mika.heiskanen@fmi.fi> - 26.12.3-1.fmi
- Repackaged due to the ABI change of the date library in macgyver

* Mon Nov 30 2026 Mika Heiskanen <mika.heiskanen@fmi.fi> - 26.11.30-1.fmi
- GDAL error messages are now included in the exceptions thrown when a GDAL call fails

* Thu Nov 19 2026 Andris Pavēnis <andris.pavenis@fmi.fi> - 26.11.19-1.fmi
- Support newer versions of eccodes and require eccodes >= 2.48.0

* Fri Nov 13 2026 Mika Heiskanen <mika.heiskanen@fmi.fi> - 26.11.13-1.fmi
- Added includes no longer provided indirectly by SmartMet library headers

* Wed Nov 11 2026 Mika Heiskanen <mika.heiskanen@fmi.fi> - 26.11.11-1.fmi
- Fixed typos in messages, comments and identifiers

* Tue Nov  3 2026 Mikko Visa <mikko.visa@fmi.fi> 26.11.3-1.fmi
- bufrtoqd: do not overwrite a valid value with a missing one

* Mon Oct 26 2026 Andris Pavēnis <andris.pavenis@fmi.fi> 26.10.26-1.fmi
- Bump version

* Sat Oct 17 2026 Mika Heiskanen <mika.heiskanen@fmi.fi> - 26.10.17-1.fmi
- combineHistory: the output data is no longer leaked when an error is thrown
- pgm2qd: free the converted query data
- synop2qd: read the date of subsequent BUOY messages from the message itself
- qdcrop MakeHPlaceDescriptor: use the X-offset for the right edge in non-legacy mode
- qdcombine: make LevelLessThan a strict weak ordering
- qdpoint ValidRow: advance to the next parameter also for missing levels and meta parameters
- qdsplit: remove the skipped memory mapped temporary file also in non-verbose mode
- ProjectionParser: report missing central latitude and longitude as required
- Split functions with a cognitive complexity above 25 into smaller helpers, no functional changes
- pgm2qd: remove the -e option, which has had no effect since the projections are built on the
  FMI sphere
- qddifference: accept the documented -d option
- qdfilter: remove the nonexistent -l option from the help
- qdproject: reject the obsolete -g -G -w -W options instead of failing with an internal error
- h5toqd: remove a debug print of the area for Latvian style corners

* Fri Oct 16 2026 Mika Heiskanen <mika.heiskanen@fmi.fi> - 26.10.16-1.fmi
- h5toqd skips PVOL bins outside the target grid explicitly
- qdinterpolatearea no longer leaks the target grid
- gribtoqd: removed the unused wgrib2qd conversion path
- The Hdf5File constructor no longer uses already destroyed members when cleaning up after an error
- Fixed compiler warnings and clang-tidy findings (unused code, unreachable code, empty statements, member initialization, parameter passing, noexcept), no functional changes

* Thu Oct 15 2026 Mika Heiskanen <mika.heiskanen@fmi.fi> - 26.10.15-1.fmi
- Declare member functions and parameters const where nothing is modified (const correctness), no functional changes
- Requires 26.10.15 versions of newbase, calculator, imagine, smarttools due to their ABI changes
- Initialize GRIB projection parameters and round with std::lround
- nctoqd: skip level types without parameters instead of dereferencing their missing meta info
- Fixed mechanical clang-tidy findings (internal linkage, unused parameters, initialization, redundant code), no functional changes
- Fixed clang-tidy style findings (loops, nested conditionals, dead code)
- NetCDF raster read errors are now reported instead of using unread data
- Fixed clang-tidy correctness findings (member initialization, rule of five, printf formats, dead stores)
- radartoqd reports BUFR subset extraction errors

* Sun Oct 11 2026 Mika Heiskanen <mika.heiskanen@fmi.fi> - 26.10.11-1.fmi
- Invalid numbers are now detected instead of silently becoming 0 or a numeric prefix
- Failed file writes, closes and seeks are now reported instead of being ignored
- Fixed gribtoqd and grib2toqd -D leaving GRIB_DEFINITION_PATH pointing to freed memory
- Use setenv for TZ in qdinfo and qdsounding
- qdinfo: report missing -q for -M and -m instead of crashing
- temp2qd: check for data without levels
- gribtoqd: do not leak the buffer when realloc fails
- Use auto and return {} where clang-tidy suggests it, no functional changes
- Mark overriding methods override and use nullptr, no functional changes
- Use = default and using declarations where clang-tidy suggests it, no functional changes
- Remove redundant void parameter lists and use bool literals, no functional changes
- Use emplace and C++ standard library headers where clang-tidy suggests it, no functional changes
- Use raw string literals and std::make_shared where clang-tidy suggests it, no functional changes
- Use range-based for loops where clang-tidy suggests it, no functional changes
- Parenthesize macro arguments where clang-tidy suggests it

* Wed Oct 07 2026 Mika Heiskanen <mika.heiskanen@fmi.fi> - 26.10.7-1.fmi
- qdpoint reads one timezone area covering all the given locations instead of the whole globe when there are more than five of them, unless they are spread over more than 90x60 degrees

* Sat Sep 26 2026 Mika Heiskanen <mika.heiskanen@fmi.fi> - 26.9.26-1.fmi
- qdpoint resolves local timezones from the timezone-boundary-builder polygons of smartmet-timezones instead of the timezone.shz raster
- qdpoint reads the timezone polygons on demand and only near the printed locations
- Fixed local times of all but the first location when printing several locations (the TZ setting was never changed after the first call)

* Thu Jul  9 2026 Mika Heiskanen <mika.heiskanen@fmi.fi> - 26.7.9-1.fmi
- Fixed eccodes requirement

* Mon Jul 06 2026 Mika Heiskanen <mika.heiskanen@fmi.fi> - 26.7.6-1.fmi
- Dropped the libecbufr dependency: bufrtoqd now uses eccodes, and radartoqd
  only ever used the OPERA libbufr library, so the -lecbufr link was removed

* Fri Jul 03 2026 Mika Heiskanen <mika.heiskanen@fmi.fi> - 26.7.3-2.fmi
- bufrtoqd now decodes BUFR with eccodes instead of libecbufr, which is much
  faster on large multi-subset messages (e.g. high resolution soundings) and
  decodes all subsets correctly
- Linked jemalloc into all tools to reduce the eccodes per-message allocation
  overhead

* Fri Jul  3 2026 Mika Heiskanen <mika.heiskanen@fmi.fi> - 26.7.3-1.fmi
- bufrtoqd fixes

* Tue Jun 30 2026 Mika Heiskanen <mika.heiskanen@fmi.fi> - 26.6.30-1.fmi
- bufrtoqd speed improvements

* Fri Jun 26 2026 Mika Heiskanen <mika.heiskanen@fmi.fi> 26.6.26-1.fmi
- Thread naming: Named the GRIB conversion worker threads

* Mon Apr 13 2026 Mika Heiskanen <mika.heiskanen@fmi.fi> - 26.4.13-1.fmi
- Repackaged due to API changes

* Thu Mar 26 2026 Mika Heiskanen <mika.heiskanen@fmi.fi> - 26.3.26-2.fmi
- Fixed nctoqd to accept floating point times which may have fractional parts (QDTOOLS-123)

* Thu Mar 26 2026 Mika Heiskanen <mika.heiskanen@fmi.fi> - 26.3.26-1.fmi
- nctoqd now uses GDAL to read the input data, was using NetCDF C++ libraries directly

* Fri Feb  6 2026 Andris Pavēnis <andris.pavenis@fmi.fi> 26.2.6-1.fmi
- h5toqd: fix endian support for newer h5pp versions

* Wed Feb  4 2026 Andris Pavēnis <andris.pavenis@fmi.fi> 26.2.4-1.fmi
- Update to proj-9.7, gdal-3.12, fmt-12

* Mon Nov  3 2025 Mika Heiskanen <mika.heiskanen@fmi.fi> - 25.11.3-1.fmi
- Added h5toqd --quiet

* Wed Oct  8 2025 Mika Heiskanen <mika.heiskanen@fmi.fi> - 25.10.8-1.fmi
- Enabled new RR product

* Wed Sep 24 2025 Mika Heiskanen <mika.heiskanen@fmi.fi> - 25.9.24-1.fmi
- Added combineHistory -S option for handling historical data

* Mon May 26 2025 Andris Pavēnis <andris.pavenis@fmi.fi> 25.5.26-1.fmi
- qddiffrence improvements

* Tue May 20 2025 Andris Pavēnis <andris.pavenis@fmi.fi> 25.5.20-1.fmi
- nctoqd: Fix bug that prevented copying values to SQD

* Wed Apr 16 2025 Andris Pavēnis <andris.pavenis@fmi.fi> 25.4.16-1.fmi
- nctoqd and others: use netCDF C++4 instead odf obsolete netcdfpp

* Tue Apr 15 2025 Mika Heiskanen <mika.heiskanen@fmi.fi> - 25.4.15-1.fmi
- gribtoqd is now tolerant for unknown level types

* Mon Apr 14 2025 Mika Heiskanen <mika.heiskanen@fmi.fi> - 25.4.14-1.fmi
- Added support for lowCloudLayer, middleCloudLayer and highCloudBottom level types

* Tue Mar 25 2025 Andris Pavēnis <andris.pavenis@fmi.fi> 25.3.25-1.fmi
- h5toqd: use h5pp instead of MXADataModel

* Tue Feb 18 2025 Andris Pavēnis <andris.pavenis@fmi.fi> 25.2.18-1.fmi
- Update to gdal-3.10, geos-3.13 and proj-9.5

* Wed Jan 22 2025 Mika Heiskanen <mika.heiskanen@fmi.fi> - 25.1.22-1.fmi
- Added mostUnstableParcel level type to gribtoqd

* Mon Dec 23 2024 Mika Heiskanen <mika.heiskanen@fmi.fi> - 24.12.23-1.fmi
- qdstat speed improvements

* Fri Nov 29 2024 Mika Heiskanen <mika.heiskanen@fmi.fi> - 24.11.29-1.fmi
- Silence bufrtoqd debug prints

* Thu Nov 28 2024 Andris Pavēnis <andris.pavenis@fmi.fi> 24.11.28-1.fmi
- Repackage dues to smartmet-library-macgyver changes (and some small updates)

* Wed Aug  7 2024 Andris Pavēnis <andris.pavenis@fmi.fi> 24.8.7-1.fmi
- Update to gdal-3.8, geos-3.12, proj-94 and fmt-11

* Mon Jul 22 2024 Andris Pavēnis <andris.pavenis@fmi.fi> 24.7.22-1.fmi
- Replace BOOST_FOREACH and boost::array

* Wed Jul 17 2024 Andris Pavēnis <andris.pavenis@fmi.fi> 24.7.17-1.fmi
- Do not link with libboost_filesystem

* Fri Jul 12 2024 Andris Pavēnis <andris.pavenis@fmi.fi> 24.7.12-1.fmi
- Replace many boost library types with C++ standard library ones

* Mon Jun 17 2024 Mika Heiskanen <mika.heiskanen@fmi.fi> - 24.6.17-1.fmi
- Fixed gribtoqd to use eccodes variables in degrees instead of using grib2divider etc

* Thu May 16 2024 Andris Pavēnis <andris.pavenis@fmi.fi> 24.5.16-1.fmi
- Clean up boost date-time uses

* Mon May  6 2024 Andris Pavēnis <andris.pavenis@fmi.fi> 24.5.6-1.fmi
- Use Date library (https://github.com/HowardHinnant/date) instead of boost date_time

* Wed Apr 24 2024 Mika Heiskanen <mika.heiskanen@fmi.fi> - 24.4.24-1.fmi
- Ignore LaDInDegrees in gribtoqd since the corners are given in degrees, and hence the value has no real meaning

* Mon Mar 11 2024 Mika Heiskanen <mika.heiskanen@fmi.fi> - 24.3.11-1.fmi
- Bug fix to qdtogrib handling of Mercator GRIBs.

* Fri Feb 23 2024 Mika Heiskanen <mika.heiskanen@fmi.fi> 24.2.23-1.fmi
- Full repackaging

* Tue Jan 30 2024 Mika Heiskanen <mika.heiskanen@fmi.fi> 24.1.30-1.fmi
- Repackaged due to newbase ABI changes

* Fri Jan 26 2024 Mika Heiskanen <mika.heiskanen@fmi.fi> - 24.1.26-1.fmi
- Bug fix to gribtoqd

* Thu Jan  4 2024 Mika Heiskanen <mika.heiskanen@fmi.fi> - 24.1.4-1.fmi
- Added mode and median to qdstat output

* Thu Nov  2 2023 Mika Heiskanen <mika.heiskanen@fmi.fi> - 23.11.2-1.fmi
- Fixed gribtoqd errors in handling Mercator projections

* Wed Oct 18 2023 Andris Pavēnis <andris.pavenis@fmi.fi> 23.10.18-1.fmi
- Repackage due to dependency changes

* Wed Oct 11 2023 Pertti Kinnia <pertti.kinnia@fmi.fi> - 23.10.11-1.fmi
- Added AWSMETAR stations from avidb. Also added some missing foreign stations having METARs in avidb

* Fri Sep 15 2023 Pertti Kinnia <pertti.kinnia@fmi.fi> - 23.9.15-1.fmi
- Repackaged due to updated mdsplib

* Tue Aug 29 2023 Pertti Kinnia <pertti.kinnia@fmi.fi> - 23.8.29-1.fmi
- metar2qd bug fixes (STU-21605)
- Fixed bug causing the first input METAR to be lost
- Added detection of NCD and NSC
- msdplib was also fixed not to lose T/Td and QNH with CAVOK

* Fri Jul 28 2023 Andris Pavēnis <andris.pavenis@fmi.fi> 23.7.28-1.fmi
- Repackage due to bulk ABI changes in macgyver/newbase/spine

* Wed Jul 12 2023 Andris Pavēnis <andris.pavenis@fmi.fi> 23.7.12-1.fmi
- Use postgresql 15, gdal 3.5, geos 3.11 and proj-9.0

* Tue Mar 28 2023 Mika Heiskanen <mika.heiskanen@fmi.fi> - 23.3.28-1.fmi
- Use standard edition station listing

* Wed Feb 22 2023 Mika Heiskanen <mika.heiskanen@fmi.fi> - 23.2.22-1.fmi
- Fixed qdtogrib to set Di/Dj for Mercator data

* Wed Feb  1 2023 Pertti Kinnia <pertti.kinnia@fmi.fi> - 23.2.1-1.fmi
* Added h5toqd COMP ACRR (kFmiPrecipitationAmount) and COMP QIND (kFmiSignalQualityIndex)

* Thu Jan 26 2023 Pertti Kinnia <pertti.kinnia@fmi.fi> - 23.1.26-1.fmi
- Added qd2csv optional switch -latlon to output lat,lon too

* Thu Jan  5 2023 Mika Heiskanen <mika.heiskanen@fmi.fi> - 23.1.5-1.fmi
- Changed h5toqd to ignore +x_0 and +y_0 projection settings

* Tue Jan  3 2023 Mika Heiskanen <mika.heiskanen@fmi.fi> - 23.1.3-1.fmi
- Fixed handling of stereographic projections in GRIB to querydata conversions

* Fri Dec  9 2022 Mika Heiskanen <mika.heiskanen@fmi.fi> - 22.12.9-1.fmi
- Added qdcrop options for altering the producer (-N for name and -D for the ID)

* Thu Oct  6 2022 Mika Heiskanen <mika.heiskanen@fmi.fi> - 22.10.6-1.fmi
- Removed qd2geotiff as obsolete

* Wed Sep 28 2022 Mika Heiskanen <mika.heiskanen@fmi.fi> - 22.9.28-1.fmi
- Fixed qd2geotiff rotated latlon scale calculations to use proper inverse transforms

* Tue Sep 27 2022 Mika Heiskanen <mika.heiskanen@fmi.fi> - 22.9.27-1.fmi
- Fixed qd2geotiff handling of rotated latlon areas

* Thu Sep  8 2022 Mika Heiskanen <mika.heiskanen@fmi.fi> - 22.9.8-1.fmi
- Fixed kriging2qd to preserve the origin time minutes

* Thu Sep  1 2022 Mika Heiskanen <mika.heiskanen@fmi.fi> - 22.9.1-1.fmi
- Fixed qdtogrib lat_ts setting for stereographic projections

* Wed Aug 31 2022 Mika Heiskanen <mika.heiskanen@fmi.fi> - 22.8.31-1.fmi
- Fixed qdtogrib to use projectionCentreFlag instead of projectionCenterFlag (changed in ecCodes 2.17)

* Wed Aug 24 2022 Mika Heiskanen <mika.heiskanen@fmi.fi> - 22.8.24-1.fmi
- Fixed resolution calculations in qdinfo

* Fri Aug 19 2022 Andris Pavēnis <andris.pavenis@fmi.fi> 22.8.19-1.fmi
- nctoqd: update error handling

* Thu Aug 18 2022 Mika Heiskanen <mika.heiskanen@fmi.fi> - 22.8.18-1.fmi
- Fixed gtibtoqd to handle atmosphereSingleLayer data

* Thu Jun 30 2022 Andris Pavēnis <andris.pavenis@fmi.fi> 22.6.30-1.fmi
- Fix build problems for RHEL 9 and avoid some warnings

* Tue Jun 21 2022 Andris Pavēnis <andris.pavenis@fmi.fi> 22.6.21-1.fmi
- Add support for RHEL9, upgrade libpqxx to 7.7.0 (rhel8+) and fmt to 8.1.1

* Fri Jun 10 2022 Mika Heiskanen <mika.heiskanen@fmi.fi> - 22.6.10-2.fmi
- Added NFmiArea::SetGridSize calls required for grid interpolations in the WGS84 branch

* Fri Jun 10 2022 Mika Heiskanen <mika.heiskanen@fmi.fi> - 22.6.10-1.fmi
- Fixed kriging2qd to use metric bbox for CreateLegacyYKJArea

* Thu Jun  9 2022 Mika Heiskanen <mika.heiskanen@fmi.fi> - 22.6.9-1.fmi
- Improved code to be fully indepent of the newbase branch

* Wed Jun  8 2022 Mika Heiskanen <mika.heiskanen@fmi.fi> - 22.6.8-2.fmi
- Improved kriging2qd to work in both master and WGS84 branches

* Wed Jun  8 2022 Mika Heiskanen <mika.heiskanen@fmi.fi> - 22.6.8-1.fmi
- qdinfo prints more information with option -x
- several commands no longer depend explicitly on the branch of the installed newbase

* Tue May 24 2022 Mika Heiskanen <mika.heiskanen@fmi.fi> - 22.5.24-1.fmi
- Repackaged due to NFmiArea ABI changes

* Fri May 20 2022 Mika Heiskanen <mika.heiskanen@fmi.fi> - 22.5.20-1.fmi
- Repackaged due to ABI changes to newbase LatLon methods

* Wed May 18 2022 Mika Heiskanen <mika.heiskanen@fmi.fi> - 22.5.18-1.fmi
- Use newbase NFmiAreaTools to create legacy projections when possible

* Fri Jan 21 2022 Andris Pavēnis <andris.pavenis@fmi.fi> 22.1.21-1.fmi
- Repackage due to upgrade of packages from PGDG repo: gdal-3.4, geos-3.10, proj-8.2

* Tue Dec  7 2021 Andris Pavēnis <andris.pavenis@fmi.fi> 21.12.7-1.fmi
- Update to postgresql 13 and gdal 3.3

* Tue Nov 16 2021 Pertti Kinnia <pertti.kinnia@fmi.fi> - 21.11.16-1.fmi
- qdcrop: use CopyNonGridData for copying data for multifiles, FillGridDataFullMT does not handle multifiles yet (QDTOOLS-117)

* Fri Nov  5 2021 Pertti Kinnia <pertti.kinnia@fmi.fi> - 21.11.5-1.fmi
- Fixed bufrtoqd bug in handling missing message timestamp seconds

* Thu Oct 28 2021 Pertti Kinnia <pertti.kinnia@fmi.fi> - 21.10.28-1.fmi
- Fixed bufrtoqd bug in handling sounding altitudes, first message was lost when started processing next sounding (QDTOOLS-115)
- Fixed bogus date in changelog
- Fixed path and names to expected results for h5toqd tests. Create directory for test output

* Mon Sep 20 2021 Mika Heiskanen <mika.heiskanen@fmi.fi> - 21.9.20-1.fmi
- Added new parameters to cnf/parameters.csv used by csv2qd

* Fri Sep 17 2021 Mika Heiskanen <mika.heiskanen@fmi.fi> - 21.9.17-1.fmi
- Fixed gribtoqd to handle data going over longitude 360

* Thu May  6 2021 Mika Heiskanen <mika.heiskanen@fmi.fi> - 21.5.6-1.fmi
- Repackaged due to NFmiAzimuthalArea ABI changes

* Tue Apr  6 2021 Mika Heiskanen <mika.heiskanen@fmi.fi> - 21.4.5-1.fmi
- Optimized qdcrop for speed

* Mon Mar  1 2021 Pertti Kinnia <pertti.kinnia@fmi.fi> - 21.3.1-1.fmi
- Repackaged due to mdsplib (metar2qd) changes

* Fri Feb 26 2021 Pertti Kinnia <pertti.kinnia@fmi.fi> - 21.2.26-1.fmi
- Repackaged due to mdsplib (metar2qd) changes

* Thu Feb 25 2021 Pertti Kinnia <pertti.kinnia@fmi.fi> - 21.2.25-1.fmi
- Repackaged due to mdsplib changes

* Thu Feb 18 2021 Mika Heiskanen <mika.heiskanen@fmi.fi> - 21.2.18-1.fmi
- Repackaged due to newbase ABI changes

* Mon Feb 15 2021 Mika Heiskanen <mika.heiskanen@fmi.fi> - 21.2.15-1.fmi
- Ported to use new interpolation APIs

* Thu Jan 28 2021 Pertti Kinnia <pertti.kinnia@fmi.fi> - 21.1.28-1.fmi
- bufrtoqd: round sounding times to nearest hour; QDTOOLS-88

* Mon Jan 25 2021 Andris Pavenis <andris.pavenis@fmi.fi> - 21.1.25-1.fmi
- Build update: use makefile.inc
- Fix build for C++17

* Thu Jan 14 2021 Mika Heiskanen <mika.heiskanen@fmi.fi> - 21.1.14-1.fmi
- Repackaged smartmet to resolve debuginfo issues

* Tue Jan 12 2021 Pertti Kinnia <pertti.kinnia@fmi.fi> - 21.1.12-1.fmi
- Sort sounding messages prior storing to querydata and remove duplicate soundings; QDTOOLS-88

* Tue Jan  5 2021 Mika Heiskanen <mika.heiskanen@fmi.fi> - 21.1.5-1.fmi
- Upgrade to fmt 7.1.3

* Thu Dec 31 2020 Mika Heiskanen <mheiskan@rhel8.dev.fmi.fi> - 20.12.31-1.fmi
- Fixed nctoqd not to use pointers into temporaries

* Tue Dec 15 2020 Mika Heiskanen <mika.heiskanen@fmi.fi> - 20.12.15-1.fmi
- Upgrade to pgdg12

* Tue Dec  8 2020 Pertti Kinnia <pertti.kinnia@fmi.fi> - 20.12.8-1.fmi
- If requested with -t, set missing totalcloudcover octas from percentage

* Mon Dec  7 2020 Pertti Kinnia <pertti.kinnia@fmi.fi> - 20.12.7-1.fmi
- Added Low/Middle/HighCloudType and PresentWeater filtering (accept cloudtypes 1-9 and presentweather 0-199 only, otherwise missing value) and options to disable TotalCloudCover percentage conversion and to set PressureChange value's sign to match PressureTendency value (QDTOOLS-87)

* Tue Dec  1 2020 Mika Heiskanen <mika.heiskanen@fmi.fi> - 20.12.1-1.fmi
- Changed qdinterpolatearea default number of threads to be 4 to avoid excessive cache trashing for large files

* Mon Nov 30 2020 Mika Heiskanen <mika.heiskanen@fmi.fi> - 20.11.30-1.fmi
- Added qdinterpolate option -t for selecting the maximum thread count

* Tue Nov 24 2020 Pertti Kinnia <pertti.kinnia@fmi.fi> - 20.11.24-1.fmi
- Fixed bugs in joining takeoff, level flight and landing phase amdar messages; e.g. joined level flight and landing messages were lost when new takeoff phase was started
- Set correct phase of flight for joined messages

* Tue Nov 17 2020 Pertti Kinnia <pertti.kinnia@fmi.fi> - 20.11.17-1.fmi
- Added level handling for amdars; BRAINSTORM-1934

* Tue Nov 10 2020 Mika Heiskanen <mika.heiskanen@fmi.fi> - 20.11.10-1.fmi
- qdinfo -a -T now prints UTC times and qdinfo -A -t local times

* Fri Oct 30 2020 Mika Heiskanen <mika.heiskanen@fmi.fi> - 20.10.30-1.fmi
- Added qdsoundingindex -t option for enabling multiple threads

* Wed Oct 28 2020 Mika Heiskanen <mika.heiskanen@fmi.fi> - 20.10.28-1.fmi
- Upgrade to fmt 7.1

* Tue Sep 29 2020 Mika Heiskanen <mika.heiskanen@fmi.fi> - 20.9.29-1.fmi
- qdinterpolatetime and qdinterpolatearea now fix U/V and WindVector components from wind speed and direction

* Thu Sep  3 2020 Mika Heiskanen <mheiskan@rhel8.dev.fmi.fi> - 20.9.3-1.fmi
- Removed spine dependency by using Fmi::Exception

* Thu Aug 27 2020 Mika Heiskanen <mika.heiskanen@fmi.fi> - 20.8.27-1.fmi
- NFmiGrid API changed

* Tue Aug 25 2020 Mika Heiskanen <mika.heiskanen@fmi.fi> - 20.8.25-1.fmi
- Repackaged due to eccodes upgrade

* Fri Aug 21 2020 Mika Heiskanen <mika.heiskanen@fmi.fi> - 20.8.21-1.fmi
- Upgrade to fmt 6.2

* Wed Jul  1 2020 Mika Heiskanen <mika.heiskanen@fmi.fi> - 20.7.1-1.fmi
- gribtoqd now produces WGS84 latlon data by default instead of using +R +towgs84=0,0,0

* Tue Jun  2 2020 Mika Heiskanen <mika.heiskanen@fmi.fi> - 20.6.2-1.fmi
- Repackaged with the latest newbase

* Thu May 28 2020 Mika Heiskanen <mika.heiskanen@fmi.fi> - 20.5.28-1.fmi
- Use Gis-library ProjInfo

* Wed May 13 2020 Mika Heiskanen <mika.heiskanen@fmi.fi> - 20.5.13-1.fmi
- gribtoqd now assumes the level value is zero if vertical.level setting is not available

* Fri Apr 24 2020 Mika Heiskanen <mika.heiskanen@fmi.fi> - 20.4.24-1.fmi
- Repackaged

* Sat Apr 18 2020 Mika Heiskanen <mika.heiskanen@fmi.fi> - 20.4.18-1.fmi
- Upgrade to Boost 1.69

* Thu Apr  2 2020 Mika Heiskanen <mika.heiskanen@fmi.fi> - 20.4.2-1.fmi
- Added combineHistory

* Wed Apr  1 2020 Mika Heiskanen <mika.heiskanen@fmi.fi> - 20.4.1-1.fmi
- Use NFmiCoordinateMatrix instead of NFmiDataMatrix<NFmiPoint>

* Fri Mar 27 2020 Mika Heiskanen <mika.heiskanen@fmi.fi> - 20.3.27-1.fmi
- Added kriging2qd

* Fri Feb 21 2020 Mika Heiskanen <mika.heiskanen@fmi.fi> - 20.2.21-1.fmi
- qdstat now skips WindVectorMS automatically for not being suitable for simple mean/max calculations

* Wed Feb 19 2020 Mika Heiskanen <mika.heiskanen@fmi.fi> - 20.2.19-1.fmi
- Fixed nctoqd -h output

* Tue Feb 18 2020 Mika Heiskanen <mika.heiskanen@fmi.fi> - 20.2.18-2.fmi
- Fixed bufrtoqd data copying loop to use --usebufrname correctly

* Tue Feb 18 2020 Mika Heiskanen <mika.heiskanen@fmi.fi> - 20.2.18-1.fmi
- metar2qd option -W prevents packaging wind components to one TotalWind parameter

* Thu Feb 13 2020 Mika Heiskanen <mika.heiskanen@fmi.fi> - 20.2.13-1.fmi
- bufrtoqd now uses config file column 1 (code) instead of column 2 (name) to avoid ambiguities for parameters with the same name
- Added bufrtoqd --usebufrname to revert to the old behaviour

* Thu Feb  6 2020 Mika Heiskanen <mika.heiskanen@fmi.fi> - 20.2.6-1.fmi
- NFmiPoint Z-coordinate was removed from the ABI

* Fri Jan 17 2020 Mika Heiskanen <mika.heiskanen@fmi.fi> - 20.1.17-1.fmi
- qdcombine can now combine point data too

* Wed Jan  8 2020 Mika Heiskanen <mika.heiskanen@fmi.fi> - 20.1.8-1.fmi
- NFmiPoint ABI changed

* Fri Dec 13 2019 Mika Heiskanen <mika.heiskanen@fmi.fi> - 19.12.13-1.fmi
- Repackaged due to NFmiArea API changes

* Wed Dec 11 2019 Mika Heiskanen <mika.heiskanen@fmi.fi> - 19.12.11-1.fmi
- Upgrade to GDAL 3.0

* Wed Dec  4 2019 Mika Heiskanen <mika.heiskanen@fmi.fi> - 19.12.4-1.fmi
- Fixed dependency to be on gdal-libs instead of gdal
- Use -fno-omit-frame-pointer for a better profiling and debugging experience
* Fri Nov 29 2019 Mika Heiskanen <mika.heiskanen@fmi.fi> - 19.11.29-1.fmi
- Increased space reserved for qdstat counters

* Fri Nov 22 2019 Mika Heiskanen <mika.heiskanen@fmi.fi> - 19.11.22-1.fmi
- qdinfo now displays parameter limits with "-" instead of 32700

* Thu Nov 21 2019 Mika Heiskanen <mika.heiskanen@fmi.fi> - 19.11.21-1.fmi
- gribtoqd now supports shape of the earth parameters

* Wed Nov 20 2019 Mika Heiskanen <mika.heiskanen@fmi.fi> - 19.11.20-1.fmi
- Repackaged due to newbase API changes

* Tue Nov 19 2019 Mika Heiskanen <mika.heiskanen@fmi.fi> - 19.11.19-1.fmi
- Repackaged to get NFmiStreamQueryData default info version up to 7

* Tue Nov 12 2019 Mika Heiskanen <mika.heiskanen@fmi.fi> - 19.11.12-2.fmi
- Fixed nctoqd to work for sample polar stereographic data

* Tue Nov 12 2019 Mika Heiskanen <mika.heiskanen@fmi.fi> - 19.11.12-1.fmi
- Added nctoqd --info option for printing dimensionality summary
- Added nctoqd --xdim --ydim --zdim and --tdim options
- Added level handling to nctoqd
- Fixed nctoqd to analyze dimensions from NcDim variables instead of variable units

* Tue Nov  5 2019 Mika Heiskanen <mika.heiskanen@fmi.fi> - 19.11.5-1.fmi
- gribtoqd no longer limits output size, option -m has no effect

* Thu Oct 31 2019 Mika Heiskanen <mika.heiskanen@fmi.fi> - 19.10.31-1.fmi
- Rebuilt due to newbase API/ABI changes

* Tue Oct 22 2019 Mika Heiskanen <mika.heiskanen@fmi.fi> - 19.10.22-1.fmi
- Added PressureTendency to default parameters.csv file

* Fri Sep 27 2019 Mika Heiskanen <mika.heiskanen@fmi.fi> - 19.9.27-1.fmi
- Repackaged due to ABI changes in SmartMet libraries

* Thu Sep 19 2019 Pertti Kinnia <pertti.kinnia@fmi.fi> - 19.9.19-1.fmi
- gribtoqd uses separate parameter structure to store pressure parameter info for ground data RH calculation

* Wed Sep 11 2019 Pertti Kinnia <pertti.kinnia@fmi.fi> - 19.9.11-1.fmi
- gribtoqd accepts ground level data to calculate RH

* Thu Sep  5 2019 Mika Heiskanen <mika.heiskanen@fmi.fi> - 19.9.5-1.fmi
- bufrtoqd now tries to choose the station data with the most "accurate" coordinates

* Wed Sep  4 2019 Mika Heiskanen <mika.heiskanen@fmi.fi> - 19.9.4-1.fmi
- Added bufrtoqd --roundtohours option
- bufrtoqd now uses stations.csv coordinates instead of message coordinates to avoid multiple instances of the same station

* Tue Sep  3 2019 Mika Heiskanen <mika.heiskanen@fmi.fi> - 19.9.3-1.fmi
- Fixed qdinfo to recognize LCC and WebMercator projections

* Tue Jun 11 2019 Mika Heiskanen <mika.heiskanen@fmi.fi> - 19.6.11-1.fmi
- Added ILHF to the stations list

* Fri Jun  7 2019 Mika Heiskanen <mika.heiskanen@fmi.fi> - 19.6.7-1.fmi
- gribtoqd now supports the Lambert conformal projection

* Mon Apr  1 2019 Mika Heiskanen <mika.heiskanen@fmi.fi> - 19.4.1-1.fmi
- Fixed gribtoqd to handle projection types in version independent manner

* Thu Mar  7 2019 Mika Heiskanen <mika.heiskanen@fmi.fi> - 19.3.7-1.fmi
- Added qdpoint --wgs84 option

* Wed Feb 20 2019 Mika Heiskanen <mika.heiskanen@fmi.fi> - 19.2.20-1.fmi
- Added Visibility to parameters.csv

* Fri Feb 15 2019 Mika Heiskanen <mika.heiskanen@fmi.fi> - 19.2.15-1.fmi
- h5toqd now has default filename replacements for "%PLC" etc, and the defaults can be modified from the command line
- option -h now documents the available filename replacements

* Thu Feb  7 2019 Mika Heiskanen <mika.heiskanen@fmi.fi> - 19.2.7-1.fmi
- Improved bufrtoqd error checking on bad message dates

* Tue Nov 13 2018 Pertti Kinnia <pertti.kinnia@fmi.fi> - 18.11.13-1.fmi
- Adjust invalid NFmiMetTime timestamps (stepped forward to nonexistent date, e.g. 31.9) to 1'st day of next month

* Sun Sep 16 2018 Mika Heiskanen <mika.heiskanen@fmi.fi> - 18.9.16-1.fmi
- Repackaged since calculator library API changed

* Wed Aug 22 2018 Mika Heiskanen <mika.heiskanen@fmi.fi> - 18.8.22-1.fmi
- Fixed typo in bufrtoqd help text

* Tue Aug 14 2018 Mika Heiskanen <mika.heiskanen@fmi.fi> - 18.6.14-1.fmi
- Fixed bufr replication flag to be persistent across messages in a single file

* Wed Jun 13 2018 Mika Heiskanen <mika.heiskanen@fmi.fi> - 18.6.13-1.fmi
- Added option h5toqd --startepochs to use the interval start time as the valid time

* Wed May 16 2018 Mika Heiskanen <mika.heiskanen@fmi.fi> - 18.5.16-1.fmi
- Added option qdcrop -n for renaming parameters

* Sat May 12 2018 Mika Heiskanen <mika.heiskanen@fmi.fi> - 18.5.12-1.fmi
- gribtoqd -y is now deprecated and j-coordinate scan direction is detected automatically

* Fri May  4 2018 Mika Heiskanen <mika.heiskanen@fmi.fi> - 18.5.4-2.fmi
- h5toqd now works for RaVaKe data which may store scalars into one element vectors

* Fri May  4 2018 Mika Heiskanen <mika.heiskanen@fmi.fi> - 18.5.4-1.fmi
- For now gribtoqd and gribt2toqd error on flipped data only for stereographic projections

* Thu May  3 2018 Mika Heiskanen <mika.heiskanen@fmi.fi> - 18.5.3-3.fmi
- h5toqd case options now have an effect on output filename only, not on producername

* Thu May  3 2018 Mika Heiskanen <mika.heiskanen@fmi.fi> - 18.5.3-2.fmi
- h5toqd producername is now expanded similarly to the output filename

* Thu May  3 2018 Mika Heiskanen <mika.heiskanen@fmi.fi> - 18.5.3-1.fmi
- h5toqd now allows PCAPPI + RATE combination, output will be PrecipitationRate
- h5toqd now recognizes %INTERVAL as a valid output filename pattern

* Wed May  2 2018 Mika Heiskanen <mika.heiskanen@fmi.fi> - 18.5.2-1.fmi
- Repackaged since newbase NFmiEnumConverter ABI changed

* Fri Apr 27 2018 Mika Heiskanen <mika.heiskanen@fmi.fi> - 18.4.27-1.fmi
- Fixed h5toqd to generate a compact time descriptor
- Added option --prodparfix to h5toqd
- Added possibility to format output filename based on data contents

* Wed Apr 25 2018 Mika Heiskanen <mika.heiskanen@fmi.fi> - 18.4.25-1.fmi
- Fixed metar2qd to handle fog correctly
- gribtoqd and grib2toqd now error if j-scan direction is negative, required projection calculations are not implemented

* Tue Apr 24 2018 Mika Heiskanen <mika.heiskanen@fmi.fi> - 18.4.24-1.fmi
- qdtogrib -p or --packing can now be used to set the packing method

* Wed Apr 18 2018 Mika Heiskanen <mika.heiskanen@fmi.fi> - 18.4.18-1.fmi
- qdcrop -R enables reading a directory of files to be combined

* Wed Apr 11 2018 Mika Heiskanen <mika.heiskanen@fmi.fi> - 18.4.11-1.fmi
- Removed obsolete Oslo Fornebu from the stations list

* Sat Apr  7 2018 Mika Heiskanen <mika.heiskanen@fmi.fi> - 18.4.7-1.fmi
- Upgrade to boost 1.66

* Wed Apr  4 2018 Mika Heiskanen <mika.heiskanen@fmi.fi> - 18.4.4-1.fmi
- metar2qd now handles month changes better for non-NOAA type METARs

* Tue Mar 27 2018 Mika Heiskanen <mika.heiskanen@fmi.fi> - 18.3.27-1.fmi
- qdpoint -h now lists the available meta parameters

* Thu Mar 22 2018 Mika Heiskanen <mika.heiskanen@fmi.fi> - 18.3.22-2.fmi
- Changed MetaNorth calculation to use NFmiArea::TrueNorthAzimuth

* Thu Mar 22 2018 Mika Heiskanen <mika.heiskanen@fmi.fi> - 18.3.22-1.fmi
- qdpoint: Added MetaNorth parameter

* Fri Mar 16 2018 Mika Heiskanen <mika.heiskanen@fmi.fi> - 18.3.16-1.fmi
- csv2qd: added option --allstations (-A) to generate output with all listed stations

* Thu Mar 15 2018 Mika Heiskanen <mika.heiskanen@fmi.fi> - 18.3.15-1.fmi
- qdcheck: warnings is now in caps for easier detection
- qdcheck: fixed some messages to be in English

* Thu Mar  8 2018 Mika Heiskanen <mika.heiskanen@fmi.fi> - 18.3.8-1.fmi
- qdstat now recognizes precipitation form values for snow grains and ice pellets

* Wed Mar  7 2018 Mika Heiskanen <mika.heiskanen@fmi.fi> - 18.3.7-3.fmi
- qdtogrib no longer has a default producer, the default tables will be used instead

* Wed Mar  7 2018 Mika Heiskanen <mika.heiskanen@fmi.fi> - 18.3.7-2.fmi
- Fixed RPM requirements

* Wed Mar  7 2018 Mika Heiskanen <mika.heiskanen@fmi.fi> - 18.3.7-1.fmi
- qdinfo: improved tabular layout for parameter info
- qdcheck: memory map input data for improved speed

* Tue Mar  6 2018 Mika Heiskanen <mika.heiskanen@fmi.fi> - 18.3.6-1.fmi
- qdinfo: -p and -P options now report the allowed parameter range

* Mon Mar  5 2018 Mika Heiskanen <mika.heiskanen@fmi.fi> - 18.3.5-2.fmi
- qdtogrib: fixed rotated latlon coordinates to work

* Mon Mar  5 2018 Mika Heiskanen <mika.heiskanen@fmi.fi> - 18.3.5-1.fmi
- nctoqd: Added tolerance option
- nctoqd: Fix NetCDF version comparison for exactly matching conventions
- metar2qd: use current time as header if metar data is not in NOAA format

* Thu Feb 15 2018 Mika Heiskanen <mika.heiskanen@fmi.fi> - 18.2.15-1.fmi
- qdtogrib -I (--ignore-origintime) sets forecast time to first valid time instead of origin time

* Mon Feb 12 2018 Mika Heiskanen <mika.heiskanen@fmi.fi> - 18.2.12-1.fmi
- Added CF checking options to nctoqd

* Thu Feb  1 2018 Mika Heiskanen <mika.heiskanen@fmi.fi> - 18.2.1-1.fmi
- Added qdstat text printout for SmartSymbol parameter

* Wed Jan 31 2018 Mika Heiskanen <mika.heiskanen@fmi.fi> - 18.1.31-1.fmi
- nctoqd improvements
- gribtoqd now accepts levels of type 'atmosphere'

* Thu Jan 25 2018 Mika Heiskanen <mika.heiskanen@fmi.fi> - 18.1.25-1.fmi
- qdtogrib -C/--centre sets the centre name or number
- qdtogrib -S/--subcentre sets the subcentre number
- qdtogrib -L/--list-centres list the known centre names and numbers
- Fixed qdtogrib generation of dx/dy values for polar stereographic data
- C++ modernization in several files

* Mon Jan 22 2018 Mika Heiskanen <mika.heiskanen@fmi.fi> - 18.1.22-1.fmi
- qdset -w changes station id to a new one
- qdset -W changes station name to a new one

* Fri Jan 19 2018 Mika Heiskanen <mika.heiskanen@fmi.fi> - 18.1.19-1.fmi
- qdfilter -Q will process all querydata in the given directory as a multifile

* Thu Jan 18 2018 Mika Heiskanen <mika.heiskanen@fmi.fi> - 18.1.18-1.fmi
- csv2qd now only warns if it encounters an unknown station
- added option csv2qd --quiet

* Mon Jan 15 2018 Mika Heiskanen <mika.heiskanen@fmi.fi> - 18.1.15-1.fmi
- Added options -Z (--allevels) and -z (--levels) to qdstat

* Fri Jan 12 2018 Mika Heiskanen <mika.heiskanen@fmi.fi> - 18.1.12-2.fmi
- nctoqd improvements

* Fri Jan 12 2018 Mika Heiskanen <mika.heiskanen@fmi.fi> - 18.1.12-1.fmi
- Fixed qdtogrib to handle times before origin time correctly
- Fixed qdtogrib to be able to handle minute level data

* Wed Dec 20 2017 Mika Heiskanen <mika.heiskanen@fmi.fi> - 17.12.20-1.fmi
- nctoqd improvements

* Tue Dec 19 2017 Mika Heiskanen <mika.heiskanen@fmi.fi> - 17.12.19-2.fmi
- qddifference now detects different grids in the input files

* Tue Dec 19 2017 Mika Heiskanen <mika.heiskanen@fmi.fi> - 17.12.19-1.fmi
- Fixed handling of the last bin in qdstat

* Sat Dec 16 2017 Mika Heiskanen <mika.heiskanen@fmi.fi> - 17.12.16-1.fmi
- Added handling of PotentialPrecipitationType and PotentialPrecipitationForm
- Added sandstorm as a potential value for FogIntensity
- Added automatic scaling for binning

* Thu Dec  7 2017 Mika Heiskanen <mika.heiskanen@fmi.fi> - 17.12.7-1.fmi
- qdtogrib now produces a missing value bitmap if the data contains missing values

* Thu Nov 23 2017 Mika Heiskanen <mika.heiskanen@fmi.fi> - 17.11.23-1.fmi
- nctoqd is now able to handle more model data

* Wed Nov  1 2017 Mika Heiskanen <mika.heiskanen@fmi.fi> - 17.11.1-1.fmi
- Rubuilt due to GIS-library API change

* Thu Oct 19 2017 Mika Heiskanen <mika.heiskanen@fmi.fi> - 17.10.19-1.fmi
- bufrtoqd now fcloses the files to avoid reaching limits on the number of open files

* Wed Oct 18 2017 Mika Heiskanen <mika.heiskanen@fmi.fi> - 17.10.18-1.fmi
- bufrtoqd now skips bad messages in individual files instead of skipping the rest of the file

* Fri Oct 13 2017 Mika Heiskanen <mika.heiskanen@fmi.fi> - 17.10.13-1.fmi
- bufrtoqd now ignores insignificant sounding levels by default
- Replaced bufrtoqd -S and --significance by --insignificant

* Wed Oct 11 2017 Mika Heiskanen <mika.heiskanen@fmi.fi> - 17.10.11-2.fmi
- bufrtoqd no longer crashes if opening a file for reading fails

* Wed Oct 11 2017 Mika Heiskanen <mika.heiskanen@fmi.fi> - 17.10.11-1.fmi
- bufrtoqd option -S: skip sounding levels which have been marked as insignificant (code 8042)
- bufrtoqd now validates the argument to option -C (--category)

* Mon Oct  9 2017 Mika Heiskanen <mika.heiskanen@fmi.fi> - 17.10.9-2.fmi
- gribtoqd can now take multiple files, directories or patterns as parameters
- gribtoqd will no longer crash if a level value is missing, the message will be ignored

* Mon Oct  9 2017 Mika Heiskanen <mika.heiskanen@fmi.fi> - 17.10.9-1.fmi
- qdfilter -i and -I options now accept multiple hour selections simultaneously

* Wed Sep 27 2017 Mika Heiskanen <mika.heiskanen@fmi.fi> - 17.9.27-1.fmi
- qdversionchange option -N will convert TotalCloudiness from octas to percents

* Thu Sep 14 2017 Mika Heiskanen <mika.heiskanen@fmi.fi> - 17.9.14-1.fmi
- Switched from grib_api to eccodes

* Wed Sep 13 2017 Mika Heiskanen <mika.heiskanen@fmi.fi> - 17.9.13-3.fmi
- qdarea not uses the input shape even if not fully inside the single specified querydata
- Added qdarea -Q option to silence warnings on above

* Wed Sep 13 2017 Mika Heiskanen <mika.heiskanen@fmi.fi> - 17.9.13-2.fmi
- nctoqd now handles attribute_fill value correctly

* Wed Sep 13 2017 Mika Heiskanen <mika.heiskanen@fmi.fi> - 17.9.13-1.fmi
- qdstat now fails more gracefully if the statistics overflow column widths
- qdstat now prints parameter number if the name is unknown

* Mon Aug 28 2017 Mika Heiskanen <mika.heiskanen@fmi.fi> - 17.8.28-1.fmi
- Upgrade to boost 1.65

* Tue Aug 22 2017 Mika Heiskanen <mika.heiskanen@fmi.fi> - 17.8.22-2.fmi
- Fixed qdarea -c to work

* Tue Aug 22 2017 Mika Heiskanen <mika.heiskanen@fmi.fi> - 17.8.22-1.fmi
- qdarea::querydata is no longer required if qdarea -q is used

* Mon Aug 21 2017 Mika Heiskanen <mika.heiskanen@fmi.fi> - 17.8.21-2.fmi
- qdinfo -x now prints the PROJ.4 string for the data

* Mon Aug 21 2017 Mika Heiskanen <mika.heiskanen@fmi.fi> - 17.8.21-1.fmi
- qdinfo -x now prints the data bounding box in native world coordinates

* Fri Aug 18 2017 Mika Heiskanen <mika.heiskanen@fmi.fi> - 17.8.18-1.fmi
- qdset: added option -T for setting a new origin time in UTC
- gribtoqd: fixed to work with WAM data for which 1st and last longitudes are zero

* Tue Jun 20 2017 Mika Heiskanen <mika.heiskanen@fmi.fi> - 17.6.20-1.fmi
- nctoqd: improved axis name handling

* Thu Jun 15 2017 Mika Heiskanen <mika.heiskanen@fmi.fi> - 17.6.15-1.fmi
- Fixed dependency to be on jasper-libs and not on jasper

* Mon Jun  5 2017 Mika Heiskanen <mika.heiskanen@fmi.fi> - 17.6.5-1.fmi
- Added qdcrop -m parameter,limit

* Mon May 29 2017 Mika Heiskanen <mika.heiskanen@fmi.fi> - 17.5.29-1.fmi
- Fixed qdstat to count the maximum value into distributions only once

* Tue May  9 2017 Mikko Visa <mikko.visa@fmi.fi> - 17.5.9-1.fmi
- Fix qd2geotiff projection bug

* Fri May  5 2017 Mika Heiskanen <mika.heiskanen@fmi.fi> - 17.5.5-1.fmi
- Added synop2qd -r option for setting a reference time different from the wall clock for testing purposes

* Wed May  3 2017 Mika Heiskanen <mika.heiskanen@fmi.fi> - 17.5.3-2.fmi
- qdtogrib now handles negative lead times by ignoring them
- qdtogrib -v now reports if some time steps are omitted for having negative lead times
- qdtogrib -D or --dump now dumps GRIB contents using grib_api, used to be done with -v

* Wed May  3 2017 Mika Heiskanen <mika.heiskanen@fmi.fi> - 17.5.3-1.fmi
- Moved qdsignificantlevelfilter and qdclimatologydatasmoother to fmitools-package

* Sat Apr  8 2017 Mika Heiskanen <mika.heiskanen@fmi.fi> - 17.4.8-1.fmi
- Switched to using mdsplib from GitHub

* Tue Apr  4 2017 Mika Heiskanen <mika.heiskanen@fmi.fi> - 17.4.4-1.fmi
- Fixed qdversionchange to use fog and probability of thunder parameters properly

* Mon Apr  3 2017 Mika Heiskanen <mika.heiskanen@fmi.fi> - 17.4.3-1.fmi
- Added qdclimatologydatasmoother
- qdversionchange option -F specifies fog parameter to be used
- qdversionchange option -P specifies probability of thunder parameter to be used
- qdversionchange now uses all cores by default for extra speed, use -m to override

* Wed Mar 22 2017 Mika Heiskanen <mika.heiskanen@fmi.fi> - 17.3.22-1.fmi
- h5toqd now works with more parameters
- h5toqd now allows gain, offset and undetect to be missing

* Tue Mar 14 2017 Mika Heiskanen <mika.heiskanen@fmi.fi> - 17.3.14-2.fmi
- Recompiled with the latest macgyver

* Tue Mar 14 2017 Mika Heiskanen <mika.heiskanen@fmi.fi> - 17.3.14-1.fmi
- Added qdsignificantlevelfilter

* Thu Mar  9 2017 Mika Heiskanen <mika.heiskanen@fmi.fi> - 17.3.9-1.fmi
- Updated to use the latest newbase and smarttools

* Fri Feb 24 2017 Mika Heiskanen <mika.heiskanen@fmi.fi> - 17.2.24-1.fmi
- Fixed qdtogrib scanning modes, the output was upside down

* Mon Feb 13 2017 Mika Heiskanen <mika.heiskanen@fmi.fi> - 17.2.13-1.fmi
- Recompiled due to newbase API change

* Mon Feb  6 2017 Mika Heiskanen <mika.heiskanen@fmi.fi> - 17.2.6-1.fmi
- nctoqd now recognizes more ways to identify axis variables
- Added --mmap option to nctoqd to enable memory mapping the output file

* Thu Feb  2 2017 Mika Heiskanen <mika.heiskanen@fmi.fi> - 17.2.2-2.fmi
- Added qdsplit option -T which memory maps output
- Added qdcombine option -O which memory maps output

* Thu Feb  2 2017 Mika Heiskanen <mika.heiskanen@fmi.fi> - 17.2.2-1.fmi
- Fixed qdsplit to loop over the number of times instead of parameters

* Mon Jan 30 2017 Mika Heiskanen <mika.heiskanen@fmi.fi> - 17.1.30-1.fmi
- qdsplit option t can now be used to speed up the program for large input files
- qdsplit now ignores calculating the missing percentage if the limit is >= 100.

* Fri Jan 27 2017 Mika Heiskanen <mika.heiskanen@fmi.fi> - 17.1.27-1.fmi
- Recompiled due to NFmiQueryData object size change

* Mon Jan 23 2017 Mika Heiskanen <mika.heiskanen@fmi.fi> - 17.1.23-1.fmi
- Optimized qdcombine for speed

* Wed Jan 18 2017 Mika Heiskanen <mika.heiskanen@fmi.fi> - 17.1.18-1.fmi
- Added PCAPPI level support to h5toqd

* Thu Jan 12 2017 Mika Heiskanen <mika.heiskanen@fmi.fi> - 17.1.12-2.fmi
- Added qddifference since it is needed in the tests

* Thu Jan 12 2017 Mika Heiskanen <mika.heiskanen@fmi.fi> - 17.1.12-1.fmi
- Added qdarea from deprecated textgenapps package

* Tue Jan 10 2017 Mika Heiskanen <mika.heiskanen@fmi.fi> - 17.1.10-1.fmi
- Updated to use FMI open source naming conventions

* Fri Dec 30 2016 Veikko Punkka <veikko.punkka@fmi.fi> - 16.12.30-1.fmi
- Merged qdconversion into qdtools

* Fri Sep 30 2016 Mika Heiskanen <mika.heiskanen@fmi.fi> - 16.9.30-1.fmi
- Recompiled - Latvia seems to have a stange RHEL6 version

* Tue Jun 14 2016 Mika Heiskanen <mika.heiskanen@fmi.fi> - 16.6.14-1.fmi
- Recompiled due to newbase API changes

* Fri May 20 2016 Mika Heiskanen <mika.heiskanen@fmi.fi> - 16.5.20-2.fmi
- Fixed qdscript to add the parameter only once

* Fri May 20 2016 Mika Heiskanen <mika.heiskanen@fmi.fi> - 16.5.20-1.fmi
- Fixed qdscript to preserve the producer

* Tue Apr 19 2016 Mika Heiskanen <mika.heiskanen@fmi.fi> - 16.4.19-1.fmi
- Fixed qdcrop option -W
- Improved qdcrop option -S documentation

* Thu Mar 17 2016 Mika Heiskanen <mika.heiskanen@fmi.fi> - 16.3.17-1.fmi
- New newbase parameters

* Tue Jan 26 2016 Mika Heiskanen <mika.heiskanen@fmi.fi> - 16.1.26-1.fmi
- qdcrop -M now picks the desired minute from the data

* Sun Jan 17 2016 Mika Heiskanen <mika.heiskanen@fmi.fi> - 16.1.17-1.fmi
- newbase API changed

* Mon Nov 30 2015 Mika Heiskanen <mika.heiskanen@fmi.fi> - 15.11.30-1.fmi
- qdstat distributions now describe enumerated roadmodel parameter values

* Mon Nov 23 2015 Mika Heiskanen <mika.heiskanen@fmi.fi> - 15.11.23-1.fmi
- Optimized loops in qdcheck, qdcombine, qdcrop, qdfilter, qdmissing, qdsplit and qdstat

* Mon Nov  9 2015 Mika Heiskanen <mika.heiskanen@fmi.fi> - 15.11.9-1.fmi
- Recompiled due to new newbase parameter names

* Wed Oct 28 2015 Mika Heiskanen <mika.heiskanen@fmi.fi> - 15.10.28-1.fmi
- Stopped using deprecated number_cast functions

* Mon Jun 22 2015 Mika Heiskanen <mika.heiskanen@fmi.fi> - 15.6.22-1.fmi
- Added MetaFeelsLike
- Added MetaSummerSimmer

* Wed Jun 17 2015 Mika Heiskanen <mika.heiskanen@fmi.fi> - 15.6.17-1.fmi
- Recompiled to recognize new de-icing parameters

* Wed May 27 2015 Mika Heiskanen <mika.heiskanen@fmi.fi> - 15.5.27-1.fmi
- Added options -i and -o to qdinterpolatetime

* Wed Apr 15 2015 Mika Heiskanen <mika.heiskanen@fmi.fi> - 15.4.15-1.fmi
- newbase NFmiQueryData::LatLonCache API changed

* Thu Apr  9 2015 Mika Heiskanen <mika.heiskanen@fmi.fi> - 15.4.9-1.fmi
- newbase API changed

* Mon Mar 30 2015 Mika Heiskanen <mika.heiskanen@fmi.fi> - 15.3.30-1.fmi
- Link newbase etc dynamically

* Mon Mar 16 2015 Mika Heiskanen <mika.heiskanen@fmi.fi> - 15.3.16-1.fmi
- qdsounding no longer requires the locations file if only coordinate arguments are used

* Mon Mar  9 2015 Mika Heiskanen <mika.heiskanen@fmi.fi> - 15.3.9-1.fmi
- Added qdcrop option -A for keeping analysis time parameters

* Tue Feb 17 2015 Mika Heiskanen <mika.heiskanen@fmi.fi> - 15.2.17-2.fmi
- Recompiled to get parameter PrecipitationInstantTotal into use
- Fixed qdcrop -d option to reduce the grid size when necessary

* Tue Feb 17 2015 Mika Heiskanen <mika.heiskanen@fmi.fi> - 15.2.17-1.fmi
- Rebuilt with fixes to nearest neighbour interpolation for global data

* Mon Feb 16 2015 Mika Heiskanen <mika.heiskanen@fmi.fi> - 15.2.16-1.fmi
- Rebuilt with more interpolation fixes to newbase

* Wed Feb 11 2015 Mika Heiskanen <mika.heiskanen@fmi.fi> - 15.2.11-1.fmi
- Rebuilt with interpolation fixes to newbase

* Fri Dec  5 2014 Mika Heiskanen <mika.heiskanen@fmi.fi> - 14.12.5-1.fmi
- Rebuilt with new ravake parameters

* Tue Nov 11 2014 Mika Heiskanen <mika.heiskanen@fmi.fi> - 14.11.11-1.fmi
- Rebuilt with new PrecipitationForm3 parameter

* Mon Oct 13 2014 Mika Heiskanen <mika.heiskanen@fmi.fi> - 14.10.13-1.fmi
- Rebuilt with new precipitation and buoyancy parameters (EC data)

* Wed Oct  1 2014 Tuomo Lauri <tuomo.lauri@fmi.fi> - 14.10.1-1.fmi
- Rebuilt with the new SYKE parameter

* Fri Sep 26 2014 Mika Heiskanen <mika.heiskanen@fmi.fi> - 14.9.26-1.fmi
- qdsounding now uses qdpoint::coordinates setting
- qdsounding default coordinates path is now /smartmet/share/coordinates/default.txt

* Tue Sep 16 2014 Mika Heiskanen <mika.heiskanen@fmi.fi> - 14.9.16-1.fmi
- qdpoint::timezone is now by default 'local'

* Fri Sep 12 2014 Mika Heiskanen <mika.heiskanen@fmi.fi> - 14.9.12-1.fmi
- qdset -Z enables changing the level value of the data (assumed to be single level)
- qdset -L enables changing the level type of the data

* Thu Sep 11 2014 Mika Heiskanen <mika.heiskanen@fmi.fi> - 14.9.11-1.fmi
- qdpoint now has a default coordinate file /smartmet/share/coordinates/default.txt
- qdpoint now uses qdpoint::coordinates setting like other commands
- qdpoint::coordinates_path and qdpoint::coordinates_file are not used

* Fri Aug  8 2014 Mika Heiskanen <mika.heiskanen@fmi.fi> - 14.8.8-1.fmi
- Added a default dictionary for qdscripta

* Wed Aug  6 2014 Mika Heiskanen <mika.heiskanen@fmi.fi> - 14.8.6-2.fmi
- qdinfo now reports the correct WKT for latlon and rotated latlon projections

* Wed Aug  6 2014 Mika Heiskanen <mika.heiskanen@fmi.fi> - 14.8.6-1.fmi
- qdinfo now reports the correct WKT for latlon and rotated latlon projections

* Fri Aug  1 2014 Mika Heiskanen <mika.heiskanen@fmi.fi> - 14.8.1-1.fmi
- Added qdextract
- Recompiled to recognize latest newbase parameters

* Thu Oct 17 2013 Mika Heiskanen <mika.heiskanen@fmi.fi> - 13.10.17-1.fmi
- Fixed qdstat to print nan min, mean and max when there are no valid data values
- Added option -Q to qdpoint for reading an entire directory at once
- Speed optimizations to qdsoundingindex

* Thu Oct 10 2013 Mika Heiskanen <mika.heiskanen@fmi.fi> - 13.10.10-2.fmi
- Fixed qdstat to display the first bin too

* Thu Oct 10 2013 Mika Heiskanen <mika.heiskanen@fmi.fi> - 13.10.10-1.fmi
- Added qdstat command

* Wed Oct  9 2013 Mika Heiskanen <mika.heiskanen@fmi.fi> - 13.10.9-1.fmi
- qdview -S works like -s, but draws only points with valid data
- Added option -p for selecting the parameter for which the valid data is checked

* Thu Oct  3 2013 Mika Heiskanen <mika.heiskanen@fmi.fi> - 13.10.3-1.fmi
- Fixed qdscript to produce binary output on Windows
- Fixed a duplicate initialization of settings in qdscript
- Added safety checks against null results in qdscript

* Thu Sep 12 2013 mheiskan <mika.heiskanen@fmi.fi> - 13.9.12-1
- Extended qdcrop option -w to cover ranges of stations to keep and added option -W for removing stations

* Tue Sep 10 2013 lauri    <tuomo.lauri@fmi.fi>    - 13.9.10-1.fmi
- Recompiled against the new Newbase

* Thu Sep  5 2013 mheiskan <mika.heiskanen@fmi.fi> - 13.9.5-1.fmi
- Added option -o to qdfilter and qdcombine

* Tue Aug 13 2013 mheiskan <mika.heiskanen@fmi.fi> - 13.8.13-1.fmi
- Added dependency on smartmet-timezones

* Mon Aug  5 2013 mheiskan <mika.heiskanen@fmi.fi> - 13.8.5-1.fmi
- qdinterpolatearea now supports options -i and -o for input/output files

* Fri Aug  2 2013 mheiskan <mika.heiskanen@fmi.fi> - 13.8.2-1.fmi
- Recompiled with library fixes for handling Pacific querydatas

* Thu Aug  1 2013 mheiskan <mika.heiskanen@fmi.fi> - 13.8.1-1.fmi
- Fixed qdsplit to extract the basename properly if input file is a directory

* Wed Jul 31 2013 mheiskan <mika.heiskanen@fmi.fi> - 13.7.31-1.fmi
- Optimized qdsplit, qddiff and qdsmoother to use memory mapped files. Also, "-" can be used as output filename for querydata

* Tue Jul 23 2013 mheiskan <mika.heiskanen@fmi.fi> - 13.7.23-1.fmi
- Fixed thread safety issues which could have effected programs using multiple cores

* Wed Jul  3 2013 mheiskan <mika.heiskanen@fmi.fi> - 13.7.3-1.fmi
- Update to boost 1.54

* Tue Jul  2 2013 mheiskan <mika.heiskanen@fmi.fi> - 13.7.2-1.fmi
- qdfilter now supports the change function (last value minus the first one)

* Tue Jun 25 2013 mheiskan <mika.heiskanen@fmi.fi> - 13.6.25-1.fmi
- Recompiled to get 19 new parameter names into use

* Mon May 27 2013 mheiskan <mika.heiskanen@fmi.fi> - 13.5.27-1.fmi
- Recompiled to get new parameter names into use

* Wed Apr 17 2013 mheiskan <mika.heiskanen@fmi.fi> - 13.4.17-1.fmi
- qdset now uses memory mapping techniques for speed

* Mon Apr  8 2013 mheiskan <mika.heiskanen@fmi.fi> - 13.4.8-1.fmi
- qdviwe now uses memory mapping to speed up execution

* Thu Mar 21 2013 mheiskan <mika.heiskanen@fmi.fi> - 13.3.21-2.fmi
- Added option -Z to qdmissing to disable printing unimportant information
- Added option -w to qdmissing to analyze which stations have missing data

* Thu Mar 21 2013 mheiskan <mika.heiskanen@fmi.fi> - 13.3.21-1.fmi
- newbase has new parameter names for gust U- and V-components

* Wed Mar  6 2013 mheiskan <mika.heiskanen@fmi.fi> - 13.3.6-3.fmi
- qdinfo -P now prints parameter interpolation method and precision

* Wed Mar  6 2013 mheiskan <mika.heiskanen@fmi.fi> - 13.3.6-2.fmi
- Bug fix release, newbase interpolation was bugged

* Wed Mar  6 2013 mheiskan <mika.heiskanen@fmi.fi> - 13.3.6-1.fmi
- Fixed qdmissing to work for > 2GB files

* Fri Feb 22 2013 mheiskan <mika.heiskanen@fmi.fi> - 13.2.22-1.fmi
- Added option -m to qdcrop for excluding timesteps with too much missing data

* Mon Jan 14 2013 mheiskan <mika.heiskanen@fmi.fi> - 13.1.14-1.fmi
- Recompiled to get new parameter FlagDate into use

* Thu Jan 10 2013 mheiskan <mika.heiskanen@fmi.fi> - 13.1.10-1.fmi
- qdinfo now prints the center latlon too
- qdinfo now prints the WKT only in Unix

* Fri Jan  4 2013 mheiskan <mika.heiskanen@fmi.fi> - 13.1.4-1.fmi
- Recompiled due to new newbase parameter names

* Fri Dec 28 2012 mheiskan <mika.heiskanen@fmi.fi> - 12.12.28-1.fmi
- Added option -q to qdproject

* Wed Nov 28 2012 mheiskan <mika.heiskanen@fmi.fi> - 12.11.28-1.fmi
- Added option --check-dewpoint-difference to qdcheck

* Tue Nov 27 2012 mheiskan <mika.heiskanen@fmi.fi> - 12.11.27-1.el6.fmi
- Bug fix release (newbase + smarttools libraries)

* Tue Oct  2 2012 mheiskan <mika.heiskanen@fmi.fi> - 12.10.2-1.el6.fmi
- New parameter names for ice storage from newbase

* Thu Jul  5 2012 mheiskan <mika.heiskanen@fmi.fi> - 12.7.5-1.el6.fmi
- Migration to boost 1.50

* Wed Jul  4 2012 mheiskan <mika.heiskanen@fmi.fi> - 12.7.4-1.el6.fmi
- New fractile parameters in newbase

* Wed Apr 18 2012 mheiskan <mika.heiskanen@fmi.fi> - 12.4.18-1.el6.fmi
- qdinfo -h now prints correct default value for option -T
- qdinfo now recognizes depth data when printing level information
- qdpoint -w will now skip stations with invalid coordinates (32700,32700)

* Thu Mar 29 2012 mheiskan <mika.heiskanen@fmi.fi> - 12.3.29-1.el6.fmi
- qdcombine now uses memory mapping to be more efficient
- qdcombine now loops over data differently to save half of memory use

* Mon Mar 19 2012 mheiskan <mika.heiskanen@fmi.fi> - 12.3.19-1.el6.fmi
- New parameter names for LAPS in newbase

* Mon Mar 12 2012 mheiskan <mika.heiskanen@fmi.fi> - 12.3.12-1.el6.fmi
- Added option -a to qdscript for adding parameters to the data

* Fri Mar  9 2012 mheiskan <mika.heiskanen@fmi.fi> - 12.3.9-1.el6.fmi
- qdcrop -a no longer stops if a parameter already exists in the data, it is simply kept

* Fri Feb 24 2012 mheiskan <mika.heiskanen@fmi.fi> - 12.2.24-1.el5.fmi
- Recompiled with the latest newbase

* Mon Feb 13 2012 mheiskan <mika.heiskanen@fmi.fi> - 12.2.13-2.el5.fmi
- Added qdsounding -x and -y options

* Mon Feb 13 2012 mheiskan <mika.heiskanen@fmi.fi> - 12.2.13-1.el5.fmi
- qdsounding options -p and -P swapped meanings

* Wed Feb  8 2012 mheiskan <mika.heiskanen@fmi.fi> - 12.2.8-1.el6.fmi
- New parameternames into use: IceSpeed and IceDirection

* Tue Feb  7 2012 mheiskan <mika.heiskanen@fmi.fi> - 12.2.7-1.el5.fmi
- Recompiled with latest newbase parameternames and fixed wind chill formula

* Thu Jan 12 2012 mheiskan <mika.heiskanen@fmi.fi> - 12.1.12-1.el6.fmi
- Changed qdfilter to use textgen integration methods

* Fri Dec 16 2011 mheiskan <mika.heiskanen@fmi.fi> - 11.12.16-1.el6.fmi
- macgyver library bug fix

* Wed Dec 14 2011 mheiskan <mika.heiskanen@fmi.fi> - 11.12.14-1.el6.fmi
- qdgridcalc still had a couple words in Finnish

* Tue Dec 13 2011 mheiskan <mika.heiskanen@fmi.fi> - 11.12.13-1.el6.fmi
- qdcrop now checks the sanity of the time options to prevent segmentation faults

* Thu Nov 24 2011 mheiskan <mika.heiskanen@fmi.fi> - 11.11.24-1.el6.fmi
- qdinfo etc now recognize RadarBorder parameter

* Fri Nov 11 2011 mheiskan <mika.heiskanen@fmi.fi> - 11.11.11-1.el6.fmi
- qdpoint now uses a shapepack to deduce timezones

* Fri Nov  4 2011 tervo <roope.tervo@fmi.fi> - 11.11.4-1.el6.fmi
- Fixed local timezone area to be from north to Gibraltar

* Thu Nov  3 2011 mheiskan <mika.heiskanen@fmi.fi> - 11.11.3-1.el6.fmi
- Fixed qdset error message to be in English

* Fri Oct 28 2011 mheiskan <mika.heiskanen@fmi.fi> - 11.10.28-1.el6.fmi
- qdpoint -P now accepts numerical parameter names
- qdpoint -v now uses English only

* Tue Oct 25 2011 mheiskan <mika.heiskanen@fmi.fi> - 11.10.25-1.el6.fmi
- Added qdview from the qdmisc rpm

* Thu Oct 20 2011 mheiskan <mika.heiskanen@fmi.fi> - 11.10.20-1.el5.fmi
- qdinfo now reports level name as well

* Mon Oct 17 2011 mheiskan <mika.heiskanen@fmi.fi> - 11.10.17-1.el5.fmi
- Latest newbase has a new AshConcentration parameter

* Wed Oct  5 2011 mheiskan <mika.heiskanen@fmi.fi> - 11.10.5-1.el5.fmi
- Upgraded to latest newbase with new parameter names

* Tue Aug 23 2011 mheiskan <mika.heiskanen@fmi.fi> - 11.8.23-1.el5.fmi
- qdinfo no longer segfaults if -q is not used properly

* Wed Jul 20 2011 mheiskan <mika.heiskanen@fmi.fi> - 11.7.20-1.el5.fmi
- Upgrade to boost 1.47

* Thu Jul  7 2011 mheiskan <mika.heiskanen@fmi.fi> - 11.7.7-1.el5.fmi
- Recompiled to get new parameter names into use

* Tue May 31 2011 mheiskan <mika.heiskanen@fmi.fi> - 11.5.31-1.el5.fmi
- Recompile forced by major update to base libraries

* Thu May 19 2011 mheiskan <mika.heiskanen@fmi.fi> - 11.5.19-1.el5.fmi
- Merged tools from qdutils and qdputket
