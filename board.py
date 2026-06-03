import os


class Board:
    def __init__(self):
        self.posts = []
        self.file_name = "board.txt"
        self.load_file()

    def insert(self):
        title = input("제목: ")
        content = input("내용: ")
        writer = input("작성자: ")

        no = self.get_next_no()

        post = {
            "번호": no,
            "제목": title,
            "내용": content,
            "작성자": writer
        }

        self.posts.append(post)
        self.save_file()

        print("게시글이 등록되었습니다.")

    def list_posts(self):
        print("\n===== 게시판 목록 =====")

        if len(self.posts) == 0:
            print("게시글이 없습니다.")
            return

        print("번호 | 제목 | 작성자")
        print("--------------------")

        for post in self.posts:
            print(f"{post['번호']} | {post['제목']} | {post['작성자']}")

    def read_post(self):
        try:
            no = int(input("읽을 게시글 번호: "))
        except ValueError:
            print("숫자를 입력해주세요.")
            return

        for post in self.posts:
            if post["번호"] == no:
                print("\n===== 게시글 내용 =====")
                print("번호:", post["번호"])
                print("제목:", post["제목"])
                print("내용:", post["내용"])
                print("작성자:", post["작성자"])
                return

        print("해당 번호의 게시글이 없습니다.")

    def delete(self):
        try:
            no = int(input("삭제할 게시글 번호: "))
        except ValueError:
            print("숫자를 입력해주세요.")
            return

        for post in self.posts:
            if post["번호"] == no:
                self.posts.remove(post)
                self.save_file()
                print("게시글이 삭제되었습니다.")
                return

        print("해당 번호의 게시글이 없습니다.")

    def save_file(self):
        with open(self.file_name, "w", encoding="utf-8") as file:
            for post in self.posts:
                file.write(
                    f"{post['번호']}|"
                    f"{post['제목']}|"
                    f"{post['내용']}|"
                    f"{post['작성자']}\n"
                )

    def load_file(self):
        if not os.path.exists(self.file_name):
            return

        with open(self.file_name, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()

                if line == "":
                    continue

                data = line.split("|")

                if len(data) != 4:
                    continue

                post = {
                    "번호": int(data[0]),
                    "제목": data[1],
                    "내용": data[2],
                    "작성자": data[3]
                }

                self.posts.append(post)

    def get_next_no(self):
        if len(self.posts) == 0:
            return 1

        max_no = 0

        for post in self.posts:
            if post["번호"] > max_no:
                max_no = post["번호"]

        return max_no + 1

    def run(self):
        while True:
            print("\n===== 콘솔 게시판 =====")
            print("1. 등록")
            print("2. 목록")
            print("3. 읽기")
            print("4. 삭제")
            print("0. 종료")

            menu = input("메뉴 선택: ")

            if menu == "1":
                self.insert()
            elif menu == "2":
                self.list_posts()
            elif menu == "3":
                self.read_post()
            elif menu == "4":
                self.delete()
            elif menu == "0":
                print("프로그램을 종료합니다.")
                break
            else:
                print("잘못된 메뉴입니다.")
