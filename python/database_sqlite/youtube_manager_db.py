import sqlite3

# Connect to the database
conn = sqlite3.connect("youtube_videos.db")
cursor = conn.cursor()

# Create the table if it doesn't exist
cursor.execute("""
CREATE TABLE IF NOT EXISTS videos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    time TEXT NOT NULL
)
""")

conn.commit()


def list_videos():
    cursor.execute("SELECT * FROM videos")
    videos = cursor.fetchall()

    if not videos:
        print("\nNo videos found.")
    else:
        print("\nVideos:")
        for video in videos:
            print(video)


def add_video(name, time):
    cursor.execute(
        "INSERT INTO videos (name, time) VALUES (?, ?)",
        (name, time)
    )
    conn.commit()
    print("Video added successfully!")


def update_video(video_id, new_name, new_time):
    cursor.execute(
        "UPDATE videos SET name = ?, time = ? WHERE id = ?",
        (new_name, new_time, video_id)
    )
    conn.commit()

    if cursor.rowcount == 0:
        print("No video found with that ID.")
    else:
        print("Video updated successfully!")


def delete_video(video_id):
    cursor.execute(
        "DELETE FROM videos WHERE id = ?",
        (video_id,)
    )
    conn.commit()

    if cursor.rowcount == 0:
        print("No video found with that ID.")
    else:
        print("Video deleted successfully!")


def main():
    while True:
        print("\n===== YouTube Manager App =====")
        print("1. List Videos")
        print("2. Add Video")
        print("3. Update Video")
        print("4. Delete Video")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            list_videos()

        elif choice == '2':
            name = input("Enter video name: ")
            time = input("Enter video duration: ")
            add_video(name, time)

        elif choice == '3':
            try:
                video_id = int(input("Enter video ID to update: "))
                name = input("Enter new video name: ")
                time = input("Enter new video duration: ")
                update_video(video_id, name, time)
            except ValueError:
                print("Please enter a valid numeric ID.")

        elif choice == '4':
            try:
                video_id = int(input("Enter video ID to delete: "))
                delete_video(video_id)
            except ValueError:
                print("Please enter a valid numeric ID.")

        elif choice == '5':
            print("Thank you for using YouTube Manager!")
            break

        else:
            print("Invalid choice. Please try again.")

    conn.close()


if __name__ == "__main__":
    main()

