
# Copyright (C) 2020 Red Hat, Inc.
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
import glob
import os

from pyanaconda.anaconda_loggers import get_module_logger
from pyanaconda.core.configuration.anaconda import conf
from pyanaconda.modules.payloads.base.utils import sort_kernel_version_list

log = get_module_logger(__name__)


def _get_kernel_version_list_from_modules(root_path):
    """Get a list of installed kernel versions from /usr/lib/modules.

    Fallback for system roots whose /boot contains no kernel images,
    for example a live image whose kernel was never copied to /boot.
    The kernel-core package installs the kernel image as
    /usr/lib/modules/<version>/vmlinuz, so a directory only counts
    as a kernel version if it contains that file.

    :param root_path: a path to the system root
    :return: a list of kernel versions
    """
    modules_dir = os.path.join(root_path, "usr/lib/modules")
    kernel_version_list = []

    if not os.path.isdir(modules_dir):
        return kernel_version_list

    for name in os.listdir(modules_dir):
        if "-rescue-" in name:
            continue

        if os.path.isfile(os.path.join(modules_dir, name, "vmlinuz")):
            kernel_version_list.append(name)

    return kernel_version_list


def get_kernel_version_list(root_path):
    """Get a list of installed kernel versions.

    :param root_path: a path to the system root
    :return: a list of kernel versions
    """
    efi_dir = conf.bootloader.efi_dir
    files = glob.glob(root_path + "/boot/vmlinuz-*")
    files.extend(glob.glob(root_path + "/boot/efi/EFI/{}/vmlinuz-*".format(efi_dir)))

    kernel_version_list = [
        f.split("/")[-1][8:] for f in files
        if os.path.isfile(f) and "-rescue-" not in f
    ]

    if not kernel_version_list:
        # The system root has no kernel images in /boot. This happens
        # with live images whose /boot was left empty at image build
        # time; without a fallback the installed system ends up with
        # no kernel, initramfs or boot loader entries at all. Derive
        # the versions from /usr/lib/modules instead, where the
        # kernel packages always install their content.
        log.info("No kernel images found in /boot of %s, "
                 "falling back to /usr/lib/modules.", root_path)
        kernel_version_list = _get_kernel_version_list_from_modules(root_path)

    sort_kernel_version_list(kernel_version_list)
    return kernel_version_list
