import os
import shutil


def organize_files(folder_path):
    if not os.path.exists(folder_path):
        print("Folder does not exist!")
        return

    if not os.path.isdir(folder_path):
        print("Please provide a valid folder.")
        return

    for file_name in os.listdir(folder_path):

        file_path = os.path.join(folder_path, file_name)

        if os.path.isfile(file_path):

            extension = os.path.splitext(file_name)[1].lower()

            if extension:
                folder_name = extension.replace(".", "") + "_files"
            else:
                folder_name = "Other_files"

            destination_folder = os.path.join(
                folder_path, folder_name
            )

            os.makedirs(destination_folder, exist_ok=True)

            destination_path = os.path.join(
                destination_folder, file_name
            )

            try:
                shutil.move(file_path, destination_path)
                print(f"Moved: {file_name}")

            except (OSError, shutil.Error) as error:
                print(f"Error moving {file_name}: {error}")

    print("\nFile organization completed!")


def main():
    print("===== PYTHON FILE ORGANIZER =====")

    folder_path = input(
        "Enter folder path to organize: "
    ).strip().strip('"')

    try:
        organize_files(folder_path)

    except PermissionError:
        print("Permission denied!")

    except OSError as error:
        print("Error:", error)


if __name__ == "__main__":
    main()
