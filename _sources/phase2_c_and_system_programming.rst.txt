Phase 2 – C Programming & System Programming in Linux (40 Hours)
================================================================

2.1 C Programming in Linux – 8 hrs
----------------------------------
**Topics:**

- Writing C programs in Linux.
- Compiling with ``gcc``.
- ELF format basics.
- Debugging with ``gdb``.

**Hands-On:**

- Compile & debug faulty program.
- Explore ELF sections with ``readelf``.

2.2 Makefiles – 6 hrs
---------------------
**Topics:**

- Makefile structure, variables, dependencies.
- Multi-directory compilation.

**Hands-On:**

- Makefile for multi-file C project.
- ``clean`` and ``install`` targets.

2.3 File Operations – 6 hrs
---------------------------
**Topics:**

- ``open``, ``read``, ``write``, ``close``.
- File descriptors, special files in ``/dev``.

**Hands-On:**

- Read ``/etc/passwd`` in C.
- Write sensor logs to ``/tmp``.

2.4 Process Management – 6 hrs
------------------------------
**Topics:**

- Creating processes: ``fork``, ``exec``, ``system``, ``clone``.
- Managing process states.

**Hands-On:**

- Fork child process to execute a shell command.
- Create zombie & orphan processes.

2.5 Signals – 4 hrs
-------------------
**Topics:**

- Sending & handling signals.
- Custom signal handlers.

**Hands-On:**

- ``SIGINT`` handler in C.
- Trigger custom signal from another process.

2.6 Scheduler & Memory Management – 6 hrs
-----------------------------------------
**Topics:**

- Scheduling policies.
- Virtual memory & memory syscalls.

**Hands-On:**

- Set real-time priority with ``sched_setscheduler``.
- Map a file into memory with ``mmap``.

2.7 Multithreading – 4 hrs
--------------------------
**Topics:**

- POSIX threads.
- Mutexes, condition variables.

**Hands-On:**

- Multi-threaded producer-consumer application.