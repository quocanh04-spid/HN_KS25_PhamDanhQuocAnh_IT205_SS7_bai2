transaction = "  nguyEN vAn a | PYTHON-01 | 15000000 | paid  "

part = transaction.split("|")

name = part[0].title().strip()
course = part[1].strip()
money = int(part[2].strip())
status = part[3].upper().strip()


print(f"Học viên: {name}")
print(f"Khóa học: {course}")
print(f"Số tiền: {money:,} VND")
print(f"Trạng thái: {status}")
