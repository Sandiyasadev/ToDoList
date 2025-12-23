FILE_NAME = "tasks.txt"

def load_tasks():
    try:
        with open(FILE_NAME, "r") as f:
            return f.read().splitlines()
    except FileNotFoundError:
        return []

def save_tasks(tasks):
    with open(FILE_NAME, "w") as f:
        f.write("\n".join(tasks))

def show_tasks(tasks):
    print("\n=== TO-DO LIST ===")
    if not tasks:
        print("Tidak ada tugas.")
    else:
        for i, task in enumerate(tasks, 1):
            print(f"{i}. {task}")

def add_task(tasks):
    task = input("Tugas baru: ").strip()
    if task:
        tasks.append("[ ] " + task)
        save_tasks(tasks)
        print("✓ Tugas ditambahkan")

def mark_done(tasks):
    show_tasks(tasks)
    try:
        num = int(input("Nomor tugas selesai: "))
        if num < 1 or num > len(tasks):
            print("Nomor tidak ditemukan")
            return
        if "[x]" in tasks[num - 1]:
            print("Tugas sudah selesai")
        else:
            tasks[num - 1] = tasks[num - 1].replace("[ ]", "[x]", 1)
            save_tasks(tasks)
            print("✓ Tugas ditandai selesai")
    except ValueError:
        print("Input tidak valid")

def delete_task(tasks):
    show_tasks(tasks)
    try:
        num = int(input("Hapus nomor: "))
        if num < 1 or num > len(tasks):
            print("Nomor tidak ditemukan")
            return
        tasks.pop(num - 1)
        save_tasks(tasks)
        print("✓ Tugas dihapus")
    except ValueError:
        print("Input tidak valid")

def main():
    tasks = load_tasks()
    while True:
        print("\n1. Lihat")
        print("2. Tambah")
        print("3. Selesai")
        print("4. Hapus")
        print("5. Keluar")

        choice = input("Pilih: ")

        if choice == "1":
            show_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            mark_done(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            break
        else:
            print("Pilihan salah")

if __name__ == "__main__":
    main()
