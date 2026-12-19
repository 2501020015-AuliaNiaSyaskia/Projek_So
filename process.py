import os
import signal
import psutil


def terminate_process(pid):
    """Menghentikan proses menggunakan SIGTERM."""

    pid = int(pid)

    if pid <= 2 or pid == os.getpid():
        return False, "PID tidak diizinkan untuk dihentikan."

    try:
        process = psutil.Process(pid)
        process.send_signal(signal.SIGTERM)

        return True, f"SIGTERM berhasil dikirim ke PID {pid}."

    except psutil.NoSuchProcess:
        return False, "Proses tidak ditemukan."

    except psutil.AccessDenied:
        return False, "Tidak memiliki izin menghentikan proses."

    except (ValueError, TypeError):
        return False, "PID tidak valid."

    except OSError as error:
        return False, f"Terjadi kesalahan: {error}"


def force_kill_process(pid):
    """Menghentikan proses menggunakan SIGKILL."""

    pid = int(pid)

    if pid <= 2 or pid == os.getpid():
        return False, "PID tidak diizinkan untuk dihentikan."

    try:
        process = psutil.Process(pid)
        process.send_signal(signal.SIGKILL)

        return True, f"SIGKILL berhasil dikirim ke PID {pid}."

    except psutil.NoSuchProcess:
        return False, "Proses tidak ditemukan."

    except psutil.AccessDenied:
        return False, "Tidak memiliki izin menghentikan proses."

    except (ValueError, TypeError):
        return False, "PID tidak valid."

    except OSError as error:
        return False, f"Terjadi kesalahan: {error}"
