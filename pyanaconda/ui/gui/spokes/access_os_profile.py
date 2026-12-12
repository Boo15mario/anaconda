# Access OS profile spoke class
#
# Copyright (C) 2026 boo15mario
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
# 02196 USA.
#
import os

from pyanaconda.anaconda_loggers import get_module_logger
from pyanaconda.core.i18n import CN_, _
from pyanaconda.modules.common.constants.services import SERVICES
from pyanaconda.modules.common.util import is_module_available
from pyanaconda.modules.services.constants import AccessOSProfile
from pyanaconda.ui.categories.customization import CustomizationCategory
from pyanaconda.ui.gui.spokes import NormalSpoke

log = get_module_logger(__name__)

__all__ = ["AccessOSProfileSpoke"]


def is_arcade_available(root="/"):
    """Check if the Arcade profile is available in the given root.

    The sentinel is the EmulationStation-DE binary. Access OS
    installations are live installations, whose payload is the live
    filesystem, so a binary missing from the installation root will
    also be missing from the target system.

    The availability decision of the spoke is a pure function of
    this helper, so it can be tested without a GUI.

    :param str root: a path to the root to check
    :return: True if the Arcade profile can be offered
    """
    return os.path.isfile(os.path.join(root, "usr", "bin", "es-de"))


class AccessOSProfileSpoke(NormalSpoke):
    """
       .. inheritance-diagram:: AccessOSProfileSpoke
          :parts: 3
    """
    builderObjects = ["accessOSProfileWindow"]
    mainWidgetName = "accessOSProfileWindow"
    focusWidgetName = "desktop_radio"
    uiFile = "spokes/access_os_profile.glade"
    category = CustomizationCategory
    icon = "computer-symbolic"
    title = CN_("GUI|Spoke", "_Access OS Profile")

    @staticmethod
    def get_screen_id():
        """Return a unique id of this UI screen."""
        return "access-os-profile"

    @classmethod
    def should_run(cls, environment, data):
        """Should the spoke run?"""
        if not is_module_available(SERVICES):
            return False

        return NormalSpoke.should_run(environment, data)

    def __init__(self, *args):
        NormalSpoke.__init__(self, *args)
        self._services_module = SERVICES.get_proxy()
        self._arcade_available = is_arcade_available()

    def initialize(self):
        NormalSpoke.initialize(self)
        self.initialize_start()

        self._desktop_radio = self.builder.get_object("desktop_radio")
        self._arcade_radio = self.builder.get_object("arcade_radio")
        self._arcade_unavailable_label = self.builder.get_object(
            "arcade_unavailable_label")

        if not self._arcade_available:
            # The Arcade profile cannot be offered on this image.
            # Say so in the spoke instead of failing later; the
            # apply task guards the same condition again for
            # choices made without this spoke.
            self._arcade_radio.set_sensitive(False)
            self._arcade_unavailable_label.set_visible(True)

        # report that we are done
        self.initialize_done()

    def refresh(self):
        if self._arcade_selected():
            self._arcade_radio.set_active(True)
        else:
            self._desktop_radio.set_active(True)

    def apply(self):
        if self._arcade_available and self._arcade_radio.get_active():
            profile = AccessOSProfile.ARCADE
        else:
            profile = AccessOSProfile.DESKTOP

        self._services_module.AccessOSProfile = profile.value

    @property
    def status(self):
        if self._arcade_selected():
            return _("Arcade")

        return _("Desktop")

    @property
    def mandatory(self):
        # A valid choice (Desktop) exists from the start, so this
        # spoke must never block the installation.
        return False

    @property
    def completed(self):
        return True

    def _arcade_selected(self):
        """Is the Arcade profile the current effective choice?"""
        return self._arcade_available and \
            self._services_module.AccessOSProfile == AccessOSProfile.ARCADE.value
