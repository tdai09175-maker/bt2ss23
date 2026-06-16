from datetime import datetime
import os
import math

# Hằng số
BLOCK_SIZE = 4096
MEDIA_FOLDER = "media_vault"

# Danh sách file
raw_files = [
    {
        "filename": "pod_ep1.mp3",
        "size_bytes": 4500,
        "duration_sec": 180,
        "upload_at": "2026-06-10"
    },
    {
        "filename": "movie_trailer.mp4",
        "size_bytes": 105000,
        "duration_sec": 145,
        "upload_at": "2026-06-31"
    },
    {
        "filename": "clip_short.mp4",
        "size_bytes": 8200,
        "duration_sec": 15,
        "upload_at": "2026-05-15"
    }
]


def create_media_folder():
    """
    Tạo thư mục lưu trữ nếu chưa tồn tại.
    """
    if not os.path.exists(MEDIA_FOLDER):
        os.mkdir(MEDIA_FOLDER)
        print("Đã tạo thư mục media_vault.")
    else:
        print("Thư mục media_vault đã tồn tại.")


def calculate_blocks(size_bytes):
    """
    Tính số block ổ đĩa cần sử dụng.
    """
    return math.ceil(size_bytes / BLOCK_SIZE)


def parse_upload_date(date_string):
    """
    Chuyển chuỗi ngày thành đối tượng datetime.
    """
    return datetime.strptime(date_string, "%Y-%m-%d")


def process_file(file_info):
    """
    Xử lý thông tin một file.
    """
    blocks_used = calculate_blocks(file_info["size_bytes"])

    upload_date = parse_upload_date(
        file_info["upload_at"]
    )

    print("-" * 50)
    print(f"Tên file      : {file_info['filename']}")
    print(f"Kích thước    : {file_info['size_bytes']} bytes")
    print(f"Thời lượng    : {file_info['duration_sec']} giây")
    print(f"Số blocks     : {blocks_used}")
    print(f"Ngày upload   : {upload_date.date()}")


def main():
    create_media_folder()

    for file_info in raw_files:
        try:
            process_file(file_info)

        except ValueError as error:
            print(
                f"Lỗi ngày tháng ở file "
                f"{file_info['filename']}: {error}"
            )

        except KeyError as error:
            print(
                f"Thiếu dữ liệu {error} "
                f"trong file {file_info.get('filename', 'Unknown')}"
            )


if __name__ == "__main__":
    main()