Phase 1 – Linux Fundamentals & Shell (24 Hours)
===============================================

1.1 Linux Intro & Installation – 6 hrs
--------------------------------------

**Topics (click to expand):**

- :ref:`what-is-linux`
- :ref:`gnu-license`
- :ref:`kernel-subsystems`
- :ref:`installation-methods`
- :ref:`package-management`

**Hands-On (click to expand):**

- :ref:`install-ubuntu`
- :ref:`explore-proc-sys`
- :ref:`update-system`

----

.. _what-is-linux:

What is Linux?
~~~~~~~~~~~~~~
Linux is a free and open-source operating system kernel created by Linus Torvalds in 1991.  
It manages hardware resources (CPU, memory, devices) and provides system calls for applications.  
Linux is the core of distributions like Ubuntu, Fedora, Debian.

----

.. _gnu-license:

GNU License
~~~~~~~~~~~
Linux and many of its tools are released under the GNU General Public License (GPL).  
It allows free use, modification, and redistribution, but requires derivative works to also be open-source.

----

.. _kernel-subsystems:

Kernel & Subsystems
~~~~~~~~~~~~~~~~~~~
The Linux kernel includes:

- Process Management (scheduling, multitasking)  
- Memory Management (RAM, swap, virtual memory)  
- File Systems (ext4, FAT, NFS)  
- Device Drivers (network cards, USB, storage)  
- Networking Stack (TCP/IP, sockets)  

----

.. _installation-methods:

Installation Methods
~~~~~~~~~~~~~~~~~~~~
- **Dual Boot:** Install Linux alongside Windows and choose at startup.  
- **Virtual Machine (VM):** Run Linux inside VirtualBox, VMware, or KVM.  
- **WSL (Windows Subsystem for Linux):** Run Linux userland inside Windows without full virtualization.

----

.. _package-management:

Package Management & Updates
~~~~~~~~~~~~~~~~~~~~~~~~~~~~
Each distribution has its package manager:

- Debian/Ubuntu → ``apt``  
- Fedora/RedHat → ``dnf`` / ``yum``  
- Arch Linux → ``pacman``  

Package managers make it easy to install, update, and remove software.

----

.. _install-ubuntu:

Hands-On: Install Ubuntu in VirtualBox
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
Steps:  

1. Download the Ubuntu ISO.  
2. Create a new VM in VirtualBox and allocate CPU, RAM, and disk space.  
3. Boot from the ISO and install Ubuntu.  

----

.. _explore-proc-sys:

Hands-On: Explore /proc and /sys
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
Check CPU info:

.. code-block:: bash

   cat /proc/cpuinfo

Check memory info:

.. code-block:: bash

   cat /proc/meminfo

Check devices:

.. code-block:: bash

   ls /sys/class

----

.. _update-system:

Hands-On: Update system & install tools
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
Run the following commands:

.. code-block:: bash

   sudo apt update
   sudo apt upgrade -y
   sudo apt install build-essential git vim -y


1.2 Linux Shell Commands – 8 hrs
--------------------------------

**Topics (click to expand):**

- :ref:`basic-commands`
- :ref:`permissions-commands`

**Hands-On (click to expand):**

- :ref:`file-dir-management`
- :ref:`change-permissions`
- :ref:`text-tools`

----

.. _basic-commands:

Basic, Directory, File, System, and Misc Commands
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
- ``ls`` → list files  
- ``cd`` → change directory  
- ``pwd`` → print working directory  
- ``cp`` → copy files  
- ``mv`` → move/rename files  
- ``rm`` → remove files  
- ``df -h`` → disk usage  
- ``top`` → process monitoring  

----

.. _permissions-commands:

Permissions, Redirection, Piping, Command Chaining
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
- ``chmod`` → change file permissions  
- ``chown`` → change file owner  
- ``>`` and ``>>`` → redirect output to file  
- ``|`` → pipe output between commands  
- ``;`` → run multiple commands sequentially  
- ``&&`` → run next only if previous succeeds  
- ``||`` → run next only if previous fails  

----

.. _file-dir-management:

Hands-On: Create/Delete/Manage Files and Directories
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
.. code-block:: bash

   mkdir testdir
   cd testdir
   touch file1.txt file2.txt
   ls
   rm file2.txt
   cd ..
   rmdir testdir

----

.. _change-permissions:

Hands-On: Change Permissions with chmod/chown
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
.. code-block:: bash

   touch myfile.txt
   chmod 755 myfile.txt
   ls -l myfile.txt
   sudo chown $USER:$USER myfile.txt

----

.. _text-tools:

Hands-On: Use grep, find, wc, cut, awk, sed
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
Examples:

.. code-block:: bash

   grep "root" /etc/passwd
   find / -name "*.conf"
   wc -l /etc/passwd
   cut -d: -f1 /etc/passwd
   awk -F: '{print $1, $3}' /etc/passwd
   sed 's/bash/sh/g' /etc/passwd


1.3 Shell Scripting – 10 hrs
----------------------------

**Topics (click to expand):**

- :ref:`variables-operators`
- :ref:`conditionals-loops-functions`
- :ref:`debugging-scripts`

**Hands-On (click to expand):**

- :ref:`cpu-temp-script`
- :ref:`menu-tool-launcher`
- :ref:`backup-script`

----

.. _variables-operators:

Variables, Operators, Arguments
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
- Declaring variables: ``x=10``  
- Accessing: ``echo $x``  
- Script arguments: ``$1, $2, $@``  
- Arithmetic: ``$((a+b))``  

----

.. _conditionals-loops-functions:

Conditionals, Loops, Functions
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
- ``if [ condition ]; then ... fi``  
- ``for i in 1 2 3; do ... done``  
- ``while [ condition ]; do ... done``  
- Functions:  
  ```bash
  myfunc() {
      echo "Hello $1"
  }

