from db.database import (
    create_task, read_all_tasks, read_task_by_id,
    update_task, delete_task, get_statistics
)

CATEGORIES = ["Umum", "Pekerjaan", "Pribadi", "Belajar", "Kesehatan", "Belanja", "Lainnya"]
PRIORITIES = ["Rendah", "Sedang", "Tinggi", "Mendesak"]
STATUSES = ["Belum Dikerjakan", "Sedang Berjalan", "Selesai"]


def validate_task_input(title, category, priority, status):
    errors = []
    if not title or not title.strip():
        errors.append("Judul task tidak boleh kosong.")
    if len(title.strip()) > 100:
        errors.append("Judul terlalu panjang (maks 100 karakter).")
    if category not in CATEGORIES:
        errors.append("Kategori tidak valid.")
    if priority not in PRIORITIES:
        errors.append("Prioritas tidak valid.")
    if status not in STATUSES:
        errors.append("Status tidak valid.")
    return errors


def add_task(title, description, category, priority, due_date, status):
    errors = validate_task_input(title, category, priority, status)
    if errors:
        return False, errors
    task_id = create_task(
        title.strip(), description.strip(), category, priority, due_date, status
    )
    return True, task_id


def edit_task(task_id, title, description, category, priority, due_date, status):
    errors = validate_task_input(title, category, priority, status)
    if errors:
        return False, errors
    update_task(task_id, title.strip(), description.strip(), category, priority, due_date, status)
    return True, None


def remove_task(task_id):
    delete_task(task_id)


def fetch_tasks(filter_status=None, filter_category=None, filter_priority=None):
    return read_all_tasks(filter_status, filter_category, filter_priority)


def fetch_task(task_id):
    return read_task_by_id(task_id)


def fetch_statistics():
    return get_statistics()
