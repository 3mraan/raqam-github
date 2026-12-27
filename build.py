"""يبني raqam كبرنامج مستقل فيه بايثون ومكتبته القياسية"""
import sys
import PyInstaller.__main__

SKIP = {"antigravity", "this", "idlelib", "test", "lib2to3"}
args = ["--onefile", "--console", "--name", "raqam"]
for name in sorted(sys.stdlib_module_names):
    if name not in SKIP and not name.startswith("_"):
        args += ["--collect-submodules", name, "--hidden-import", name]
PyInstaller.__main__.run(args + ["raqam.py"])
