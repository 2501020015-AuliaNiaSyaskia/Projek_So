import psutil


def get_resource_usage():
    """Mengambil informasi CPU, RAM, dan disk."""

    cpu = psutil.cpu_percent(interval=None)

    memory = psutil.virtual_memory()

    disk = psutil.disk_usage("/")

    return {
        "cpu": cpu,
        "ram": memory.percent,
        "ram_used": memory.used / (1024 ** 3),
        "ram_total": memory.total / (1024 ** 3),
        "disk": disk.percent,
        "disk_used": disk.used / (1024 ** 3),
        "disk_total": disk.total / (1024 ** 3)
    }


def get_process_list():
    """Mengambil daftar proses yang sedang berjalan."""

    processes = []

    for process in psutil.process_iter(
        ["pid", "name", "username", "status", "memory_percent"]
    ):
        try:
            info = process.info

            processes.append({
                "pid": info["pid"],
                "name": info["name"] or "Unknown",
                "username": info["username"] or "Unknown",
                "status": info["status"] or "Unknown",
                "memory": info["memory_percent"] or 0,
                "cpu": process.cpu_percent(interval=None)
            })

        except (psutil.NoSuchProcess,
                psutil.AccessDenied,
                psutil.ZombieProcess):
            continue

    processes.sort(key=lambda item: item["cpu"], reverse=True)

    return processes
