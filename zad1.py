class book():
    def __init__(self, title, author, pages, pages_read):
        self.title = title
        self.author = author
        self.pages = pages
        self.pages_read = 0

    def prikazi_info(self):
        print(f"Title: {self.title}")
        print(f"Author: {self.author}")
        print(f"Pages: {self.pages}")
        print(f"Pages read: {self.preostalo()}")

    def citaj(self, pages):
        self.pages_read += pages

    def preostalo(self):
        ostatak = self.pages - self.pages_read
        return ostatak



std1 = book("Python Programming", "John Doe", 300, 0)
std1.prikazi_info()
std1.citaj(50)
print(f"Pages left to read: {std1.preostalo()}")
