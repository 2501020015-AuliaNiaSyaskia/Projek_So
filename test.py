from process import terminate_process

pid = input("Masukkan PID: ")

success, message = terminate_process(pid)

print(message)
