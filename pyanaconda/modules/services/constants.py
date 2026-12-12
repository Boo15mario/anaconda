#
# Private constants for the services module.
#
# Copyright (C) 2018 Red Hat, Inc.
#
# This copyrighted material is made available to anyone wishing to use,
# modify, copy, or redistribute it subject to the terms and conditions of
# the GNU General Public License v.2, or (at your option) any later version.
# This program is distributed in the hope that it will be useful, but WITHOUT
# ANY WARRANTY expressed or implied, including the implied warranties of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the GNU General
# Public License for more details.  You should have received a copy of the
# GNU General Public License along with this program; if not, write to the
# Free Software Foundation, Inc., 31 Milk Street #960789 Boston, MA
# 02196 USA.  Any Red Hat trademarks that are incorporated in the
# source code or documentation are not subject to the GNU General Public
# License and may only be used or replicated with the express permission of
# Red Hat, Inc.
#
from enum import Enum, unique

from pyanaconda.core.constants import (
    SETUP_ON_BOOT_DEFAULT,
    SETUP_ON_BOOT_DISABLED,
    SETUP_ON_BOOT_ENABLED,
    SETUP_ON_BOOT_RECONFIG,
)


@unique
class SetupOnBootAction(Enum):
    """The action for the fist boot setup."""

    DEFAULT = SETUP_ON_BOOT_DEFAULT
    DISABLED = SETUP_ON_BOOT_DISABLED
    ENABLED = SETUP_ON_BOOT_ENABLED
    RECONFIG = SETUP_ON_BOOT_RECONFIG


@unique
class AccessOSProfile(Enum):
    """The Access OS profile of the installed system.

    The profile is a per-install choice made in the installer
    (Access OS fork, change #5): it decides how the installed
    system is set up, not how the installer itself behaves.

    It is unrelated to the product profiles in data/profile.d
    (see pyanaconda/core/configuration/profile.py), which are
    static configuration of the installation environment detected
    from the booted medium before any user interaction.
    """

    # No profile was chosen. Handled exactly like DESKTOP.
    UNSET = ""
    # A general-purpose Access OS desktop.
    DESKTOP = "desktop"
    # Boot into the EmulationStation-DE frontend, with the
    # desktop still available underneath.
    ARCADE = "arcade"
