import subprocess
import sys

try:
    subprocess.run(["./bombsquad_server"], check=True)
except FileNotFoundError:
    print("فایل bombsquad_server پیدا نشد.")
except PermissionError:
    print("اجازه اجرا وجود ندارد. دستور chmod +x bombsquad_server را اجرا کن.")
except subprocess.CalledProcessError as e:
    print(f"سرور با کد خطای {e.returncode} متوقف شد.")