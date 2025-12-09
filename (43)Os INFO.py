import os
import platform
import sys
import sysconfig

print("\nThe Computers name is:", os.name)
print("\nThe current Operating system is:", platform.system())
print("\nThe current Operating Version:", platform.release())
print("\nThe current Operating System version:", platform.version())
print("\nThe current Operating System architecture:", sys.version_info)
print("\nThe Python Version:", sys.version.split('.')[0])
print("\nThe current Operating System Architecture:", platform.architecture())
print("\nThe current system name"), platform.machine()



