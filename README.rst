Access OS fork
==============

This repository is Alek Balaberda's (Boo15mario) fork of
`rhinstaller/anaconda <https://github.com/rhinstaller/anaconda>`_, maintained
for Access OS -- a Fedora Remix based on Fedora 45. Access OS is not provided
or supported by the Fedora Project or Red Hat, and this fork is not an
official Fedora or Red Hat product.

The working branch is ``access-os``, based on the upstream tag
``anaconda-45.30``.

Changes compared to upstream:

1. **Live-install kernel fallback.** When the live image's ``/boot`` has no
   kernel images, the installer falls back to ``/usr/lib/modules`` so the
   installed system still gets its kernel, initramfs, and boot entries.

2. **No display-mode preset for the default target.** The installer no longer
   presets the installed system's default target from the installer's display
   mode; the login-manager check decides, so graphical installs land on the
   graphical target.

3. **Access OS product profile.** A new ``accessos`` product profile
   (``data/profile.d/accessos.conf``) layered on the Fedora Workstation
   profile, selected automatically when the system's os-release ID is
   ``accessos``.

4. **Orca in the live installer.** The live installer launcher starts Orca
   before the installer when the live session's screen-reader setting is
   enabled, so the installer speaks for blind users.

The license is unchanged: GPLv2, see ``COPYING``. Upstream copyright notices
are retained.

The upstream README follows below.


Anaconda
========

Anaconda is the OS installer used by Fedora, RHEL, CentOS and other Linux distributions.


.. image:: https://copr.fedorainfracloud.org/coprs/g/rhinstaller/Anaconda/package/anaconda/status_image/last_build.png
    :alt: Build status
    :target: https://copr.fedorainfracloud.org/coprs/g/rhinstaller/Anaconda/package/anaconda/

.. image:: https://readthedocs.org/projects/anaconda-installer/badge/?version=latest
    :alt: Documentation Status
    :target: https://anaconda-installer.readthedocs.io/en/latest/?badge=latest

.. image:: https://codecov.io/gh/rhinstaller/anaconda/branch/main/graph/badge.svg
    :alt: Coverage status
    :target: https://codecov.io/gh/rhinstaller/anaconda

.. image:: https://translate.fedoraproject.org/widgets/anaconda/-/main/svg-badge.svg
    :alt: Translation status
    :target: https://translate.fedoraproject.org/engage/anaconda/?utm_source=widget


Documentation
-------------

Documentation for the Anaconda installer can be found at: https://anaconda-installer.readthedocs.io


I want to report a bug!
-----------------------

Report a new bug or a feature request at: https://bugzilla.redhat.com/


I want to contribute!
---------------------

Checkout out our easy guide at: https://anaconda-installer.readthedocs.io/en/latest/contributing.html

Or help to translate: https://translate.fedoraproject.org/engage/anaconda/


I want to do an automated installation!
---------------------------------------

Kickstart has you covered! Check out the docs at: https://pykickstart.readthedocs.io

I want to follow the project!
-----------------------------

Subscribe to our blog website at: https://rhinstaller.wordpress.com
